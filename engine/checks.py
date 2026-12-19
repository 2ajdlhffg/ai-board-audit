"""六项下单门禁：确定性检查，不重复原生 DRC 的几何间距/短路。

每条结论带证据字段、人话、和「在 EDA 里点哪里改」。无数据标
「无法检查」，永不算通过。高误报项（丝印、封装文本矛盾）只作
疑似提醒，不进下单判决。

阈值都写明来历，拿不准的只报黄：
- 电源线宽：工程里没有实际电流，<10mil 细段占长度两成以上才提醒，
  有同名铺铜的网不以走线判（铺铜可能在载流）；检测点网（如
  USB_VBUS 分压）不算电源干线。只报黄，永不单独判别下单。
- 铜距板边：<8mil（约 0.2mm 常规铣边余量）报黄，出框报红；
  连接器焊盘探出可能是设计意图，降黄请确认。圆角板框按包围盒算，
  四角附近是近似，报告里明说。
- 网络无铜：遍历 PCB 全部焊盘网络（不限原理图命名网络——自动命名
  的 U6_3 这类灯链网恰是漏布重灾区，课程板实测漏过），连着 2 个
  以上焊盘却没走线；单焊盘网不报，有同名铺铜不算，有空网名铺铜
  或内电层说不清时降黄并让用户跑原生 DRC 确认。
"""

from __future__ import annotations

import math
import re
from collections import Counter, defaultdict

# 电源网名：V33/VBUS_RAW 这类写法真板上漏过（自有候选板实测，
# 正则只认 3V3/VBUS 本体，那两条网根本没被线宽项查过）。
# 检测点不算干线：USB_VBUS（分压检测）因锚定开头天然不匹配，
# *_SENSE/_DET/_ADC/_MON/_FB 后缀也排除。VREF 不进（低电流基准）。
_NOT_SENSE = r"(?![_-]?(SENSE|DET|ADC|MON|FB|DIV)\b)"
POWER_NET = re.compile(
    r"^([+-]?(\d+(\.\d+)?V\d*|V\d{2,3}|V\d+V\d*)" + _NOT_SENSE + r"([_-].*)?"
    r"|[ADP]?GND([_-].*)?|[ADP]?(VCC|VDD)\d*([_-].*)?|VCC\d+V\d*|VDD\d+V\d*"
    r"|VBUS" + _NOT_SENSE + r"([_-].*)?|VIN|VOUT|VSYS|VBAT|VCORE|PWR"
    r"|(VIN|VOUT|VSYS|VBAT)[_-].*)$", re.I)
# 丝印警告词：作者自己写在板上的「还没定版」。只作疑似提醒不进
# 判决——丝印可能没跟上设计更新，红掉会冤枉已定版的板；但读到
# 了不说，判决全绿就是在帮人把候选版送去下单。
SILK_WARNING = re.compile(
    r"NOT[\s_-]+FOR[\s_-]+(ORDER|FAB|PRODUCTION)"
    r"|DO[\s_-]+NOT[\s_-]+(ORDER|FAB|USE)"
    r"|NOT[\s_-]+FROZEN|UNFROZEN|\bWIP\b|\bTODO\b|\bFIXME\b"
    r"|DRAFT[\s_-]+ONLY|TEST[\s_-]+ONLY"
    r"|不要下单|禁止下单|未定版|未冻结|候选版|待确认", re.I)
CONNECTOR = re.compile(r"USB|HDR|CONN|HEADER|SOCKET|TYPE-?C", re.I)
SIZES = {"0201", "0402", "0603", "0805", "1206", "1210", "1812", "2010", "2512"}
BASIC = ("基础库", "Basic Part", "Basic")
EXTENDED = ("扩展库", "Extended Part", "Extended")


def _f(check, severity, subject, message, evidence, fix, in_verdict=True):
    return {"id": f"{check}:{subject}", "check": check, "severity": severity,
            "subject": subject, "message": message, "evidence": evidence,
            "fix": fix, "in_verdict": in_verdict}


def _yes(v):
    return str(v).lower() in ("yes", "true", "1")


def run_checks(snap: dict) -> dict:
    sch, pcb = snap.get("schematic") or {}, snap.get("pcb")
    findings: list[dict] = []
    stats: dict = {}
    sch_comps = sch.get("components", [])
    pcb_comps = [c for c in (pcb or {}).get("components", []) if c.get("designator")]
    real_pcb = [c for c in pcb_comps if not c.get("pseudo")]
    by_ref = {c["designator"]: c for c in pcb_comps}

    # 1 无立创编号 + Basic/Extended 按种数
    for c in sch_comps:
        part = c.get("part") or {}
        if str(part.get("add_into_bom")).lower() == "no":
            continue  # 安装孔等不进 BOM 的不催选型
        if not part.get("lcsc_part"):
            findings.append(_f(
                "no_lcsc_part", "red", c["designator"],
                f"{c['designator']} 没有立创编号，贴片下单和 BOM 买料会卡在这里",
                f"三层属性都无 Supplier Part；器件名 {c.get('device_title') or '空'}，"
                f"值 {part.get('value') or '空'}",
                "原理图选中器件 → 属性 → 供应商编号，或用「分配供应商编号」重新选型"))
    # 料种数只算进 BOM 的：DNP/占位/自定义件常挂着料号，混进来
    # 会把换料费提醒夸大（自有候选板实测扩展 22 种、进 BOM 其实 17）
    bom_comps = [c for c in sch_comps
                 if str((c.get("part") or {}).get("add_into_bom")).lower() != "no"]
    kinds = {}
    for label, names in (("basic", BASIC), ("extended", EXTENDED)):
        kinds[label] = sorted({c["part"]["lcsc_part"] for c in bom_comps
                               if (c.get("part") or {}).get("part_class") in names
                               and c["part"].get("lcsc_part")})
    unknown = sorted({c["part"]["lcsc_part"] for c in bom_comps
                      if (c.get("part") or {}).get("lcsc_part")
                      and c["part"].get("part_class") not in BASIC + EXTENDED})
    stats["part_kinds"] = {"basic": len(kinds["basic"]),
                           "extended": len(kinds["extended"]),
                           "unknown_class": len(unknown),
                           "excluded_no_bom": len(sch_comps) - len(bom_comps),
                           "note": "按立创编号种类数算，不是颗数，只算进 BOM 的"
                                   "器件（DNP/占位不计）；扩展库换料费以嘉立创"
                                   "下单页当时价格为准，本工具不报金额"}
    if kinds["extended"]:
        findings.append(_f(
            "no_lcsc_part", "info", "扩展库种数",
            f"扩展库料 {len(kinds['extended'])} 种、基础库 {len(kinds['basic'])} 种"
            f"（另有 {len(unknown)} 种没标库别）；换料费按种收，下单前看一眼值不值",
            "立创编号去重：" + "、".join(kinds["extended"][:12]),
            "想省钱：BOM 里把扩展库料换成基础库同规格；不想动就认这笔", False))

    # 2 位号一致性
    if not pcb:
        findings.append(_f("designators", "unable", "PCB", "没有 PCB，位号一致性无法检查",
                           "快照无 PCB", "先在 EDA 里更新 PCB"))
    else:
        sch_refs = {c["designator"] for c in sch_comps
                    if str((c.get("part") or {}).get("convert_to_pcb")).lower() != "no"}
        pcb_refs = [c["designator"] for c in real_pcb]
        for ref in sorted(sch_refs - set(pcb_refs)):
            findings.append(_f("designators", "red", ref,
                               f"{ref} 原理图里有、PCB 上没有，板回来会少件",
                               "原理图位号集 − PCB 位号集",
                               "EDA 原理图 → 设计 → 更新 PCB，看它有没有被带过去"))
        for ref in sorted(set(pcb_refs) - sch_refs):
            findings.append(_f("designators", "yellow", ref,
                               f"{ref} PCB 上有、选中原理图页里没有（多页工程可能在别页，请确认）",
                               "PCB 位号集 − 原理图位号集（伪元件已排除）",
                               "核对是不是别页器件或忘了删的残留"))
        for ref, n in Counter(pcb_refs).items():
            if n > 1:
                findings.append(_f("designators", "red", ref,
                                   f"PCB 上 {ref} 出现 {n} 次，贴片会贴错",
                                   f"PCB 元件位号计数 {n}",
                                   "PCB 里搜位号，改掉或删掉重复那个"))

    # 3 引脚/焊盘差异
    if pcb:
        for c in sch_comps:
            p = by_ref.get(c["designator"])
            if not p or p.get("pseudo"):
                continue
            pins = {str(x["number"]) for x in c.get("pins", []) if x.get("number")}
            pads = {str(x["number"]) for x in p.get("pads", []) if x.get("number")}
            if not pins or not pads:
                if pins and not pads:
                    findings.append(_f("pin_pad", "unable", c["designator"],
                                       f"{c['designator']} 封装焊盘数据缺，引脚对照无法检查",
                                       f"符号 {len(pins)} 脚，封装焊盘 0",
                                       "检查封装链接是否断了"))
                continue
            missing = sorted(pins - pads)
            extra = sorted(pads - pins)
            if missing:
                findings.append(_f(
                    "pin_pad", "red", c["designator"],
                    f"{c['designator']} 原理图引脚 {'、'.join(missing)} 在封装上没有对应焊盘，"
                    "这几脚落不了板",
                    f"符号脚号 {sorted(pins)} vs 封装焊盘号 {sorted(pads)}"
                    f"（{p.get('footprint_title')}）",
                    "换封装或改符号脚号，让两边对上"))
            elif extra:
                findings.append(_f(
                    "pin_pad", "yellow", c["designator"],
                    f"{c['designator']} 封装多出焊盘 {'、'.join(extra)}"
                    "（USB 外壳脚、散热焊盘常这样，请确认不是选错封装）",
                    f"符号 {len(pins)} 脚，封装 {len(pads)} 焊盘号（{p.get('footprint_title')}）",
                    "确认多出的是外壳/散热脚就不用管"))

    routed = bool(pcb and pcb.get("tracks"))
    if pcb and not routed:
        for check in ("no_copper", "power_width", "edge"):
            findings.append(_f(check, "unable", pcb["title"],
                               "PCB 未布线，这项不适用（不是通过）",
                               "走线 0 段", "布完线再跑"))

    if routed:
        tracks = pcb["tracks"]
        track_nets = Counter(t["net"] for t in tracks if t.get("net"))
        pad_count = Counter(x["net"] for c in pcb_comps
                            for x in c.get("connections", []) if x.get("net"))
        pad_members = defaultdict(list)
        for c in pcb_comps:
            for x in c.get("connections", []):
                if x.get("net"):
                    pad_members[x["net"]].append(
                        f"{c['designator']}.{x.get('pad_number')}")
        pour_nets = {p["net"] for p in pcb.get("pours", []) if p.get("net")}
        unnamed_pour = any(not p.get("net") for p in pcb.get("pours", []))
        inner = [l for l in pcb.get("layers", [])
                 if l.get("type") in ("SIGNAL", "POWER", "PLANE")]

        # 4 网络无铜：PCB 全部焊盘网络，不只原理图命名网络
        for net in sorted(pad_count):
            if pad_count[net] >= 2 and not track_nets[net] and net not in pour_nets:
                uncertain = unnamed_pour or inner
                findings.append(_f(
                    "no_copper", "yellow" if uncertain else "red", net,
                    f"网络 {net} 连着 {pad_count[net]} 个焊盘却没有任何走线，疑似漏布线"
                    + ("；但板上有空网名铺铜/内电层，本工具说不准，请跑原生 DRC 确认"
                       if uncertain else "，板回来这条不通"),
                    f"焊盘 {'、'.join(pad_members[net][:8])}，走线 0，同名铺铜无"
                    f"（空网名铺铜 {unnamed_pour}，内层 {len(inner)}）",
                    "EDA 里高亮这个网络看飞线；跑 设计 → DRC 确认未连接项"))

        # 5 电源线宽（只黄）
        by_net = defaultdict(list)
        for t in tracks:
            if t.get("net") and t.get("width"):
                by_net[t["net"]].append(t)
        for net, ts in sorted(by_net.items()):
            if not POWER_NET.match(net):
                continue
            total = sum(t["length"] for t in ts)
            thin = [t for t in ts if t["width"] < 10]
            thin_len = sum(t["length"] for t in thin)
            severe = sum(t["length"] for t in ts if t["width"] <= 6)
            # 有铺铜豁免 10mil 提醒（铺铜可能载流），但整网长段 <=6mil
            # 连铺铜的引出线都太细，仍报黄——故障注入实测吞过一次才加的
            if net in pour_nets and severe < 200:
                continue
            if total and thin_len >= 200 and thin_len / total >= 0.2:
                findings.append(_f(
                    "power_width", "yellow", net,
                    f"电源网 {net} 有 {thin_len:.0f}mil 长的走线细于 10mil"
                    f"（占 {thin_len / total:.0%}，最细 {min(t['width'] for t in ts)}mil）。"
                    "工程里没有实际电流，这只是提醒不是判死刑：电流小就没事",
                    f"长度加权：总长 {total:.0f}mil，同名铺铜 {'有（≤6mil 长段仍提醒）' if net in pour_nets else '无'}；阈值 10mil 是经验值",
                    "估一下这条网的电流；大电流就加粗或铺铜，小信号不用管"))
        too_thin = [t for t in tracks if t.get("width") and t["width"] < 5]
        if too_thin:
            findings.append(_f(
                "power_width", "yellow", "工艺线宽",
                f"{len(too_thin)} 段走线细于 5mil，常规工艺可能做不了或加价",
                "网络：" + "、".join(sorted({t['net'] or '?' for t in too_thin})[:8]),
                "下单页确认最小线宽工艺，或把这几段加粗"))

        # 6 铜距板边
        outline = pcb.get("outline")
        if not outline or outline.get("kind") not in ("rect", "rounded_rect"):
            findings.append(_f("edge", "unable", "板框",
                               "板框缺失或非矩形，铜距板边冲刺版无法检查",
                               f"outline={outline and outline.get('kind')}",
                               "靠原生 DRC 的板框间距规则"))
        else:
            bb = outline["bbox"]

            def dist(x, y):
                return min(x - bb[0], bb[2] - x, y - bb[1], bb[3] - y)

            worst_track = {}
            for t in tracks:
                d = min(dist(*t["start"]), dist(*t["end"])) - (t.get("width") or 0) / 2
                key = t.get("net") or "无网名走线"
                worst_track[key] = min(d, worst_track.get(key, 1e9))
            for net, d in sorted(worst_track.items(), key=lambda kv: kv[1]):
                if d < 0:
                    findings.append(_f("edge", "red", f"走线 {net}",
                                       f"{net} 的走线出了板框 {-d:.0f}mil，铣边会切掉",
                                       f"包围盒距离 {d:.1f}mil（圆角四角为近似）",
                                       "把这段线挪回板内"))
                elif d < 8:
                    findings.append(_f("edge", "yellow", f"走线 {net}",
                                       f"{net} 走线距板边只有 {d:.0f}mil（约 0.2mm 余量以内），"
                                       "铣边公差可能啃到铜",
                                       f"包围盒距离 {d:.1f}mil",
                                       "能挪就往里挪一点"))
            for c in real_pcb:
                if c.get("x") is None:
                    continue
                a = math.radians(c.get("angle") or 0)
                worst = None
                for pad in c.get("pads", []):
                    x, y = pad.get("x") or 0, pad.get("y") or 0
                    if c.get("layer_id") == 2:
                        x = -x  # 底面元件镜像
                    gx = c["x"] + x * math.cos(a) - y * math.sin(a)
                    gy = c["y"] + x * math.sin(a) + y * math.cos(a)
                    r = max(pad.get("width") or 0, pad.get("height") or 0) / 2
                    d = dist(gx, gy) - r
                    worst = d if worst is None else min(worst, d)
                if worst is None:
                    continue
                connector = bool(CONNECTOR.search(
                    f"{c['designator']} {c.get('footprint_title') or ''}"))
                if worst < 0:
                    findings.append(_f(
                        "edge", "yellow" if connector else "red", c["designator"],
                        f"{c['designator']} 的焊盘探出板框 {-worst:.0f}mil"
                        + ("（连接器探出可能是故意的，请确认外壳和插拔）"
                           if connector else "，元件会悬空/被铣掉"),
                        f"焊盘包围盒距离 {worst:.1f}mil，封装 {c.get('footprint_title')}",
                        "确认是设计意图还是挪回板内"))
                elif worst < 8:
                    findings.append(_f(
                        "edge", "yellow", c["designator"],
                        f"{c['designator']} 焊盘距板边 {worst:.0f}mil，贴片和铣边都紧",
                        f"焊盘包围盒距离 {worst:.1f}mil",
                        "能挪就往里挪"))

    # 疑似提醒（不进判决）：丝印警告词、丝印小字、封装文本矛盾
    if pcb:
        warned = [str(s.get("text")) for s in pcb.get("silk_strings", [])
                  if s.get("text") and SILK_WARNING.search(str(s["text"]))]
        if warned:
            findings.append(_f(
                "silk_warning", "suspect", "丝印警告词",
                "板上丝印自己写着还没定版的话（"
                + "；".join(warned[:4])
                + "）。六项门禁再绿，也先确认这块到底是不是要下单的版本；"
                "丝印可能没跟上更新，所以只提醒不判死刑",
                f"丝印文字 {len(pcb.get('silk_strings', []))} 处里命中 "
                f"{len(warned)} 处警告词",
                "定版了就把这行丝印改掉再下单；没定版就别被全绿骗了", False))
        small = [s for s in pcb.get("silk_strings", [])
                 if (s.get("font_size") or 99) < 32 or (s.get("stroke_width") or 99) < 6]
        if small:
            findings.append(_f(
                "silk_suspect", "suspect", "丝印小字",
                f"{len(small)} 处丝印字高<32mil 或线宽<6mil，印出来可能糊",
                "、".join(str(s.get("text"))[:12] for s in small[:8]),
                "放大字号或删掉不重要的", False))
        for c in sch_comps:
            p = by_ref.get(c["designator"])
            if not p:
                continue
            a = set(re.findall(r"\d{4}", str((c.get("part") or {}).get(
                "supplier_footprint") or ""))) & SIZES
            b = set(re.findall(r"\d{4}", str(p.get("footprint_title") or ""))) & SIZES
            if a and b and a != b:
                findings.append(_f(
                    "footprint_text_suspect", "suspect", c["designator"],
                    f"{c['designator']} 供应商封装写 {'/'.join(a)}、PCB 封装是 "
                    f"{'/'.join(b)}，文本自相矛盾（纯文本对账，实物要人确认）",
                    f"{(c.get('part') or {}).get('supplier_footprint')} vs "
                    f"{p.get('footprint_title')}",
                    "核对选型封装和板上封装是不是一个", False))

    order = {"red": 0, "yellow": 1, "unable": 2, "suspect": 3, "info": 4}
    findings.sort(key=lambda x: (order[x["severity"]], x["check"], str(x["subject"])))
    return {"findings": findings, "stats": stats,
            "counts": dict(Counter(f["severity"] for f in findings)),
            "routed": routed, "has_pcb": bool(pcb),
            "note": "原生 DRC 的几何间距/短路不在这里重复；无数据标无法检查，不是通过"}
