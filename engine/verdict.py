"""下单判决与复检对比。永不无边界说「放心下单」。

判决只吃六项门禁里进判决的结论；疑似提醒和信息项单独列。
全绿也固定附查不了清单——新手最需要的不是绿章，是知道绿章
没盖住什么。
"""

from __future__ import annotations

UNCHECKED = [
    "镜像（器件/丝印翻面）", "极性电气方向对不对", "封装与实物是否一致",
    "耐压/电流/散热", "外壳与机械配合", "电路功能是否成立",
    "实时库存与价格", "几何间距与短路（请跑嘉立创EDA原生 DRC）",
    "器件本体重叠（本版未承诺）",
    "自定义图元连通性（非元件焊盘的铜/孔/触摸区搭没搭上）",
]
MARK = {"red": "🔴", "yellow": "🟡", "unable": "⚪", "suspect": "👀", "info": "ℹ️"}
CHECK_NAME = {"no_lcsc_part": "买不到料", "designators": "位号一致性",
              "pin_pad": "引脚/焊盘", "no_copper": "疑似漏布线",
              "single_pad": "单焊盘网络", "layer_reach": "层间可达",
              "power_width": "电源线宽", "edge": "铜距板边",
              "silk_suspect": "丝印疑似", "silk_warning": "丝印警告词",
              "footprint_text_suspect": "封装文本疑似"}


def judge(snap: dict, checks: dict) -> dict:
    findings = checks["findings"]
    reds = [f for f in findings if f["severity"] == "red" and f["in_verdict"]]
    yellows = [f for f in findings if f["severity"] == "yellow" and f["in_verdict"]]
    unable = [f for f in findings if f["severity"] == "unable"]
    if not checks["has_pcb"]:
        level, headline = "not_ready", "还不能下单：没有 PCB"
    elif not checks["routed"]:
        level, headline = "not_ready", "还不能下单：PCB 还没布线"
    elif reds:
        level, headline = "do_not_order", f"先别下单：{len(reds)} 条红项会让你花冤枉钱"
    elif yellows:
        level, headline = "order_with_eyes", f"可以下单，但先看这 {len(yellows)} 条黄项"
    else:
        level = "green_with_bounds"
        headline = "六项门禁没查出红黄项——但这不是「放心下单」，没查的在下面"
    # 先修清单：同类型不等于同根因（两处漏布是两个网络、两个位置，
    # 合并掉一条用户就会漏修）。红项 <=3 时逐条全列、不合并；红项
    # >3 时才按检查类型合并到最多 3 条，每条明写「另有 N 条同类」，
    # 没进清单的类型另行计数——完整清单永远在红项逐条里。无红时
    # 黄项同规则。
    pool = reds or yellows
    first, more = [], None
    if len(pool) <= 3:
        first = [dict(f, same_type_extra=0) for f in pool]
        if reds and len(first) < 3:  # 红全列后有空位才补黄，不挤掉红
            first += [dict(f, same_type_extra=0)
                      for f in yellows[:3 - len(first)]]
    else:
        groups = {}
        for f in pool:
            groups.setdefault(f["check"], []).append(f)
        shown = list(groups.values())[:3]
        for g in shown:
            item = dict(g[0], same_type_extra=len(g) - 1)
            if len(g) > 1:
                item["fix_first_note"] = (
                    f"另有 {len(g) - 1} 条同类（不同网络/位置，不是同一处），"
                    "见完整逐条清单，别只修这一条")
            first.append(item)
        rest = list(groups.values())[3:]
        if rest:
            more = (f"先修清单只列前 3 类；另有 {len(rest)} 类、"
                    f"{sum(len(g) for g in rest)} 条未进先修清单，"
                    "见完整逐条清单。")
    return {"level": level, "headline": headline, "fix_first": first,
            "fix_first_more": more,
            "reds": len(reds), "yellows": len(yellows),
            "unable": [f["message"] for f in unable],
            "unchecked": UNCHECKED,
            "boundary": "判决只覆盖六项确定性门禁和选中 PCB；选板理由："
                        + str((snap.get("selection") or {}).get("pcb_reason"))}


def diff_checks(before: dict, after: dict) -> dict:
    """复检对比：按结论 id 比，修掉/新增/还在。严重度变化算还在并注明。"""
    b = {f["id"]: f for f in before["findings"]}
    a = {f["id"]: f for f in after["findings"]}
    return {
        "fixed": [b[k] for k in sorted(b.keys() - a.keys())],
        "new": [a[k] for k in sorted(a.keys() - b.keys())],
        "remaining": [{**a[k], "was": b[k]["severity"]}
                      for k in sorted(a.keys() & b.keys())],
    }


def verdict_report(snap: dict, checks: dict, verdict: dict,
                   diff: dict | None = None) -> str:
    lines = [f"# {snap.get('project', {}).get('name')} · 下单门禁与判决", "",
             f"## 判决：{verdict['headline']}", "",
             verdict["boundary"], ""]
    if verdict["fix_first"]:
        lines += ["### 先修这几条", ""]
        for i, f in enumerate(verdict["fix_first"], 1):
            lines += [f"{i}. {MARK[f['severity']]} {f['message']}",
                      f"   - 证据：{f['evidence']}",
                      f"   - 在 EDA 里：{f['fix']}"]
            if f.get("fix_first_note"):
                lines.append(f"   - ⚠️ {f['fix_first_note']}")
        if verdict.get("fix_first_more"):
            lines.append(verdict["fix_first_more"])
        lines.append("")
    lines += ["## 六项门禁逐条", ""]
    gate = [f for f in checks["findings"] if f["in_verdict"]]
    if not gate:
        lines += ["六项都没查出问题（无法检查项见判决边界）。", ""]
    for f in gate:
        lines += [f"- {MARK[f['severity']]} **{CHECK_NAME.get(f['check'], f['check'])}**"
                  f" {f['message']}",
                  f"  - 证据：{f['evidence']}；改法：{f['fix']}"]
    rest = [f for f in checks["findings"] if not f["in_verdict"]]
    if rest:
        lines += ["", "## 疑似提醒与信息（不进判决）", ""]
        for f in rest:
            lines.append(f"- {MARK[f['severity']]} {f['message']}（{f['evidence']}）")
    stats = checks.get("stats", {}).get("part_kinds")
    if stats:
        lines += ["", f"料种数：基础库 {stats['basic']} 种、扩展库 {stats['extended']} 种、"
                      f"未标库别 {stats['unknown_class']} 种。{stats['note']}。"]
    if diff is not None:
        lines += ["", "## 复检对比", "",
                  f"- 修掉 {len(diff['fixed'])} 条："
                  + ("、".join(f['id'] for f in diff['fixed']) or "无"),
                  f"- 新增 {len(diff['new'])} 条："
                  + ("、".join(f['id'] for f in diff['new']) or "无"),
                  f"- 还在 {len(diff['remaining'])} 条："
                  + ("、".join(f['id'] for f in diff['remaining']) or "无")]
    lines += ["", "## 查不了清单（全绿也不删）", ""]
    lines += [f"- {x}" for x in verdict["unchecked"]]
    lines += ["", "本工具不冒充板厂 DFM 认证，不判断电路设计本身对不对。", ""]
    return "\n".join(lines)
