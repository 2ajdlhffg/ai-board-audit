"""命令行入口。

    python -m engine.cli boards <工程>           # 只列全部 PCB 状态
    python -m engine.cli scan <工程> -o snapshot.json
    python -m engine.cli scan <工程> --pcb PCB1  # 人读摘要打到屏幕

    python -m engine.cli audit <工程> --out-dir 审板结果   # 一条龙：快照+讲解包+门禁+判决报告（md+单文件HTML）
    python -m engine.cli check snapshot.json --html 判决报告.html  # 已有快照时单独出 HTML
    python -m engine.cli pack snapshot.json -o pack.json
    python -m engine.cli verify snapshot.json claims.json -o 对账报告.md

退出码：0 成功/对账全过；1 对账有被推翻或格式错；2 工程/参数问题（找不到工程、指定的板不存在）。
未布线、无 PCB 不是程序错误，照常出快照并在 warnings 里明说。
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .html_report import html_report
from .parse_eprj3 import build_snapshot
from .checks import run_checks
from .inject import inject
from .mutation import mutation_report, run_mutation
from .report import reconciliation_report
from .verdict import diff_checks, judge, verdict_report
from .verify_claims import explain_pack, verify


def summary(snap: dict) -> str:
    lines = [f"# {snap['project']['name']} · 工程快照摘要",
             f"schema v{snap['schema_version']}；PCB 单位 mil，原理图单位 10mil", ""]
    lines.append("## 全部 PCB（索引配对不可信，先看状态再选板）")
    if not snap["pcbs"]:
        lines.append("- 没有 PCB")
    for p in snap["pcbs"]:
        outline = p.get("outline") or {}
        size = (f"{outline.get('width_mm')}×{outline.get('height_mm')}mm"
                if outline.get("width_mm") else outline.get("kind") or "无板框")
        state = "已布线" if p["routed"] else "未布线（相关检查不适用，不是通过）"
        lines.append(
            f"- {p['title']}：{state}；元件 {p['component_count']}，"
            f"走线 {p['line_count']} 直线 + {p['arc_count']} 弧，过孔 {p['via_count']}，"
            f"焊盘连接 {p['pad_net_count']}，丝印文字 {p['silk_string_count']}，"
            f"板框 {size}，删除墓碑 {p['tombstones']}")
    lines += ["", f"选板理由：{snap['selection']['pcb_reason']}",
              f"选原理图理由：{snap['selection']['schematic_reason']}", ""]

    sch = snap.get("schematic")
    if sch:
        no_part = [c["designator"] for c in sch["components"]
                   if not c["part"]["lcsc_part"]]
        lines += ["## 原理图",
                  f"- 器件 {sch['component_count']} 个（伪器件跳过 "
                  f"{sch['pseudo_components_skipped']}），命名网络 {len(sch['named_nets'])} 个",
                  f"- 无立创编号：{'、'.join(no_part) if no_part else '无'}",
                  "- 原理图侧没有现成引脚-网络表，连接真值以 PCB 焊盘连接为准", ""]
    pcb = snap.get("pcb")
    if pcb:
        connected = sum(1 for c in pcb["components"]
                        for n in c["connections"] if n["net"])
        pseudo = [c["designator"] for c in pcb["components"] if c["pseudo"]]
        lines += ["## 选中的 PCB",
                  f"- {pcb['title']}：元件 {pcb['component_count']}，"
                  f"网络 {len(pcb['nets'])}，焊盘连接 {pcb['pad_net_count']}"
                  f"（其中已连网络 {connected}），铺铜 {pcb['pour_count']} 块",
                  f"- 伪元件（二维码/0 焊盘/无 Unique ID）："
                  f"{'、'.join(x for x in pseudo if x) if pseudo else '无'}", ""]
    if snap["warnings"]:
        lines.append("## 边界与降级")
        lines += [f"- {w}" for w in snap["warnings"]]
        lines.append("")
    lines.append("快照没有的事实（电流、温度、库存、功能是否成立）必须拒答，不许猜。")
    return "\n".join(lines)


def _board_image(explicit, project=None):
    """板图 base64 内嵌用。显式给了就必须读到（读不到报错，不静默）；
    没给时 audit 自动找工程目录内/旁边的 board.png（案例1即如此），
    找不到就无图降级。只收 png/jpg 且 ≤3MB，防报告被大图撑爆。"""
    candidates = [Path(explicit)] if explicit else []
    if not explicit and project:
        p = Path(project)
        candidates = [p / "board.png", p.parent / "board.png"]
    for path in candidates:
        if not path.is_file():
            if explicit:
                raise ValueError(f"板图不存在：{path}")
            continue
        data = path.read_bytes()
        if len(data) > 3 * 1024 * 1024:
            if explicit:
                raise ValueError(f"板图超过 3MB，不内嵌：{path}")
            return None, "image/png"
        mime = ("image/png" if data[:8] == b"\x89PNG\r\n\x1a\n"
                else "image/jpeg" if data[:3] == b"\xff\xd8\xff" else None)
        if mime is None:
            if explicit:
                raise ValueError(f"板图只支持 PNG/JPG：{path}")
            return None, "image/png"
        return data, mime
    return None, "image/png"


def _utf8_console():
    # Windows 中文控制台默认 GBK，🔴 等符号会让 print 直接崩；统一 UTF-8
    for stream in (sys.stdout, sys.stderr):
        try: stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError): pass


def main(argv=None) -> int:
    _utf8_console()
    parser = argparse.ArgumentParser(prog="board-verdict",
                                     description="AI画的板，我敢下单吗")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (("boards", "列出全部 PCB 状态"),
                            ("scan", "解析工程，出快照 JSON 和人读摘要")):
        cmd = sub.add_parser(name, help=help_text)
        cmd.add_argument("project", help=".eprj3 文件或工程目录")
        cmd.add_argument("--pcb", help="指定 PCB 标题/文件/uuid")
        cmd.add_argument("--sch", help="指定原理图名/文件/uuid")
        if name == "scan":
            cmd.add_argument("-o", "--out", help="快照 JSON 输出路径")
            cmd.add_argument("--summary-out", help="人读摘要 Markdown 输出路径")
    pk = sub.add_parser("pack", help="快照 JSON -> 喂模型的精简讲解包")
    pk.add_argument("snapshot"); pk.add_argument("-o", "--out")
    vf = sub.add_parser("verify", help="断言表对快照确定性对账（存档回放同路）")
    vf.add_argument("snapshot"); vf.add_argument("claims")
    vf.add_argument("-o", "--out", help="对账报告 Markdown 输出路径")
    vf.add_argument("--json-out", help="对账结果 JSON 输出路径")
    vf.add_argument("--lecture", help="模型讲解原文 Markdown，附进报告")
    ck = sub.add_parser("check", help="快照 JSON -> 六项门禁与下单判决")
    ck.add_argument("snapshot"); ck.add_argument("-o", "--out")
    ck.add_argument("--json-out", help="门禁结果 JSON（复检对比用）")
    ck.add_argument("--before", help="上一次门禁 JSON，出复检对比")
    ck.add_argument("--html", help="一页 HTML 判决报告输出路径（单文件双击即看）")
    ck.add_argument("--board-image", help="板图 PNG/JPG，base64 内嵌进 HTML")
    ck.add_argument("--case-note",
                    help="案例披露一句话（如板的来历），HTML 顶部判决前正常字号展示")
    mu = sub.add_parser("mutate", help="程序化变异测试：随机改真断言看对账抓多少")
    mu.add_argument("snapshot")
    mu.add_argument("--claims", help="模型存档断言；不给则从快照派生（非模型成绩）")
    mu.add_argument("--seed", type=int, default=20261219)
    mu.add_argument("--count", type=int)
    mu.add_argument("-o", "--out"); mu.add_argument("--json-out")
    au = sub.add_parser("audit", help="一条龙：工程 -> 快照+讲解包+六门禁+判决报告（给了 --claims 再加讲解对账）")
    au.add_argument("project", help=".eprj3 文件或工程目录")
    au.add_argument("--pcb"); au.add_argument("--sch")
    au.add_argument("--out-dir", default="审板结果", help="结果目录（默认 ./审板结果）")
    au.add_argument("--claims", help="模型断言表 JSON，给了就一起对账")
    au.add_argument("--lecture", help="模型讲解原文 Markdown")
    au.add_argument("--case-note",
                    help="案例披露一句话（如板的来历），HTML 顶部判决前正常字号展示")
    au.add_argument("--claims-note",
                    help="本次对账口径一句话（如非盲测/穷举构造），紧贴 HTML 对账表同字号展示")
    au.add_argument("--before", help="上一次 checks.json，出复检对比")
    au.add_argument("--html", help="HTML 判决报告另存路径（默认已附带 审板结果/判决报告.html）")
    au.add_argument("--board-image",
                    help="板图 PNG/JPG 内嵌进 HTML；不给则自动找工程旁 board.png，没有就无图")
    ij = sub.add_parser("inject", help="故障注入到工程副本（原工程不动）")
    ij.add_argument("project"); ij.add_argument("dst")
    ij.add_argument("--lcsc", required=True); ij.add_argument("--net", required=True)
    ij.add_argument("--power-net", required=True)
    ij.add_argument("--designator", required=True); ij.add_argument("--pcb")
    args = parser.parse_args(argv)
    if args.command == "audit":
        try:
            snap = build_snapshot(args.project, pcb=args.pcb, schematic=args.sch)
            checks = run_checks(snap); verdict = judge(snap, checks)
            diff = (diff_checks(json.loads(Path(args.before).read_text(encoding="utf-8")), checks)
                    if args.before else None)
            out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)
            dump = lambda name, obj: (out/name).write_text(
                json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
            dump("snapshot.json", snap); dump("pack.json", explain_pack(snap))
            dump("checks.json", checks)
            parts = [summary(snap), "", verdict_report(snap, checks, verdict, diff)]
            bad = verdict["level"] in ("do_not_order", "not_ready")
            outcome = lecture = None
            if args.claims:
                doc = json.loads(Path(args.claims).read_text(encoding="utf-8"))
                outcome = verify(snap, doc); dump("verify.json", outcome)
                lecture = Path(args.lecture).read_text(encoding="utf-8") if args.lecture else None
                parts += ["", reconciliation_report(snap, outcome, lecture)]
                bad = bad or bool(outcome["metrics"]["refuted"] or outcome["schema_errors"])
            else:
                parts += ["", "讲解对账还没跑：把 pack.json 喂给大模型出断言表后，"
                          "重跑 audit --claims claims.json，或单独跑 verify。"]
            text = "\n".join(parts)
            (out/"审板报告.md").write_text(text + "\n", encoding="utf-8")
            img, mime = _board_image(args.board_image, args.project)
            page = html_report(snap, checks, verdict, diff, outcome,
                               lecture, img, mime,
                               claims_note=args.claims_note,
                               case_note=args.case_note)
            (out/"判决报告.html").write_text(page, encoding="utf-8")
            if args.html:
                Path(args.html).write_text(page, encoding="utf-8")
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"错误：{exc}", file=sys.stderr); return 2
        print(text)
        print(f"\n结果已写：{out}/（snapshot.json / pack.json / checks.json / "
              "审板报告.md / 判决报告.html，双击 HTML 即看）", file=sys.stderr)
        return 1 if bad else 0
    if args.command == "inject":
        try:
            m = inject(args.project, args.dst, args.lcsc, args.net,
                       args.power_net, args.designator, pcb=args.pcb)
        except (OSError, ValueError) as exc:
            print(f"错误：{exc}", file=sys.stderr); return 2
        print(json.dumps(m, ensure_ascii=False, indent=1)); return 0
    if args.command in ("check", "mutate"):
        try:
            snap = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
            if args.command == "mutate":
                doc = (json.loads(Path(args.claims).read_text(encoding="utf-8"))
                       if args.claims else None)
                result = run_mutation(snap, doc, seed=args.seed, count=args.count)
                text = mutation_report(result)
                if args.json_out:
                    Path(args.json_out).write_text(
                        json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
                if args.out: Path(args.out).write_text(text, encoding="utf-8")
                print(text); return 0
            checks = run_checks(snap)
            verdict = judge(snap, checks)
            diff = (diff_checks(json.loads(Path(args.before).read_text(encoding="utf-8")), checks)
                    if args.before else None)
            img, mime = _board_image(args.board_image)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"错误：{exc}", file=sys.stderr); return 2
        text = verdict_report(snap, checks, verdict, diff)
        if args.html:
            Path(args.html).write_text(
                html_report(snap, checks, verdict, diff, board_image=img,
                            board_image_mime=mime,
                            case_note=args.case_note), encoding="utf-8")
        if args.json_out:
            Path(args.json_out).write_text(
                json.dumps(checks, ensure_ascii=False, indent=1), encoding="utf-8")
        if args.out: Path(args.out).write_text(text, encoding="utf-8")
        print(text)
        return 1 if verdict["level"] in ("do_not_order", "not_ready") else 0
    if args.command in ("pack", "verify"):
        try:
            snap = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
            if args.command == "pack":
                text = json.dumps(explain_pack(snap), ensure_ascii=False, indent=1)
                if args.out: Path(args.out).write_text(text, encoding="utf-8")
                else: print(text)
                return 0
            doc = json.loads(Path(args.claims).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"错误：{exc}", file=sys.stderr); return 2
        outcome = verify(snap, doc)
        lecture = Path(args.lecture).read_text(encoding="utf-8") if args.lecture else None
        text = reconciliation_report(snap, outcome, lecture)
        if args.json_out:
            Path(args.json_out).write_text(json.dumps(outcome, ensure_ascii=False, indent=1), encoding="utf-8")
        if args.out: Path(args.out).write_text(text, encoding="utf-8")
        print(text)
        m = outcome["metrics"]
        # 退出码：0 全过；1 有被推翻/格式错（给脚本和 Agent 判断用）；2 输入问题
        return 1 if (m["refuted"] or outcome["schema_errors"]) else 0
    try:
        snap = build_snapshot(args.project, pcb=args.pcb, schematic=args.sch)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2
    text = summary(snap)
    if args.command == "scan" and args.out:
        Path(args.out).write_text(
            json.dumps(snap, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"快照已写：{args.out}", file=sys.stderr)
    if args.command == "scan" and args.summary_out:
        Path(args.summary_out).write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
