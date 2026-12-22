"""社区公开板案例库：登记校验 + 克隆件本地审计。

纪律（见 registry.json license_policy）：工程文件不进本仓；审计结论
必须带原作者与原链接；没克隆的条目状态只能是「待克隆审计」，
不许把登记当审过。

    python cases/community_boards/audit_registry.py --check
    python cases/community_boards/audit_registry.py --audit stc32-minimal <本地克隆工程路径> [--pcb PCB1]
"""
import argparse
import json
import sys
from pathlib import Path

for _st in (sys.stdout, sys.stderr):
    try:
        _st.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from engine.checks import run_checks          # noqa: E402
from engine.parse_eprj3 import build_snapshot  # noqa: E402
from engine.verdict import judge               # noqa: E402

HERE = Path(__file__).parent
REQUIRED = ("id", "title", "author", "url", "license_stated", "status")


def load_registry(path=HERE / "registry.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate(reg):
    """返回问题列表；空 = 通过。防三件事：无来源、无授权、冒充已审。"""
    problems = []
    seen = set()
    for b in reg.get("boards", []):
        for k in REQUIRED:
            if not b.get(k):
                problems.append(f"{b.get('id', '?')} 缺 {k}")
        if b.get("id") in seen:
            problems.append(f"{b['id']} 重复登记")
        seen.add(b.get("id"))
        if not str(b.get("url", "")).startswith("https://oshwhub.com/"):
            problems.append(f"{b.get('id')} 来源不是 oshwhub 原链接")
        if "待克隆审计" not in b.get("status", "") and \
                not (HERE / "results" / f"{b.get('id')}.json").exists():
            problems.append(f"{b.get('id')} 状态写了已审但 results/ 无审计记录")
    return problems


def audit_one(board, project_path, pcb=None):
    snap = build_snapshot(project_path, pcb=pcb)
    checks = run_checks(snap)
    verdict = judge(snap, checks)
    counts = {}
    for f in checks["findings"]:
        counts[f["severity"]] = counts.get(f["severity"], 0) + 1
    return {
        "attribution": {
            "title": board["title"], "author": board["author"],
            "source_url": board["url"],
            "license_stated": board["license_stated"],
            "note": "原项目归原作者；本记录只是本工具门禁的审计结论，"
                    "红项可能是设计意图，引用须带原链接",
        },
        "verdict": verdict.get("headline"),
        "level": verdict.get("level"),
        "finding_counts": counts,
        "findings": checks["findings"],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--audit", nargs=2, metavar=("ID", "PROJECT"))
    ap.add_argument("--pcb")
    a = ap.parse_args()
    reg = load_registry()
    problems = validate(reg)
    if problems:
        print("登记校验不过：")
        for p in problems:
            print(" -", p)
        return 1
    print(f"登记校验通过：{len(reg['boards'])} 块社区板，"
          f"已审 {sum(1 for b in reg['boards'] if '待克隆' not in b['status'])}，"
          f"待克隆审计 {sum(1 for b in reg['boards'] if '待克隆' in b['status'])}；"
          f"排除 {len(reg.get('excluded', []))} 块（授权口径冲突）")
    if a.audit:
        bid, path = a.audit
        board = next((b for b in reg["boards"] if b["id"] == bid), None)
        if not board:
            print(f"登记库里没有 {bid}，先登记来源授权再审")
            return 2
        result = audit_one(board, path, a.pcb)
        out = HERE / "results" / f"{bid}.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2),
                       encoding="utf-8")
        print(f"[{board['title']} · 作者 {board['author']}] {result['verdict']}；"
              f"结论计数 {result['finding_counts']}；记录 {out}")
        print("提醒：把 registry.json 里该条 status 改为已审并注明日期，"
              "克隆工程文件不要提交进仓。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
