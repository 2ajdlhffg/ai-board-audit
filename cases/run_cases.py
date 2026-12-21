"""三案例一条命令。没给样本路径的案例明说待样本，不假装跑过。

    python cases/run_cases.py                       # 随仓合成注入+变异
    python cases/run_cases.py --public <RA6E2工程> --pcb PCB1
    python cases/run_cases.py --course <工程> --ai-board <工程>
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

for _st in (sys.stdout, sys.stderr):
    try: _st.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError): pass
sys.path.insert(0, str(Path(__file__).parent.parent))
from engine.checks import run_checks          # noqa: E402
from engine.inject import inject              # noqa: E402
from engine.mutation import run_mutation      # noqa: E402
from engine.parse_eprj3 import build_snapshot  # noqa: E402
from engine.verdict import diff_checks, judge  # noqa: E402
from engine.verify_claims import verify       # noqa: E402

HERE = Path(__file__).parent


def board(label, path, pcb=None):
    snap = build_snapshot(path, pcb=pcb)
    checks = run_checks(snap)
    print(f"[{label}] {judge(snap, checks)['headline']}；"
          f"结论 {[(f['severity'], f['id']) for f in checks['findings']]}")
    return snap, checks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--public"); ap.add_argument("--pcb")
    ap.add_argument("--course"); ap.add_argument("--course-pcb")
    ap.add_argument("--ai-board")
    a = ap.parse_args()

    snap = json.loads((HERE / "hallucination_injection" /
                       "snapshot.synthetic.json").read_text(encoding="utf-8"))
    claims = json.loads((HERE / "hallucination_injection" /
                         "injected_claims.json").read_text(encoding="utf-8"))
    out = verify(snap, claims)
    mut = run_mutation(snap, seed=20261219)
    print(f"[随仓合成] 明示注入对账 {out['metrics']}；"
          f"变异抓取率 {mut['kill_rate']}，误红率 {mut['baseline']['false_red_rate']}")

    course = a.course or str(HERE / "course_board" / "project")
    _, checks = board("案例1 自有课程板《马年挂件》", course, a.course_pcb)
    if not a.course:
        exp = json.loads((HERE / "course_board" / "expected.json")
                         .read_text(encoding="utf-8"))
        reds = sorted(f["id"] for f in checks["findings"]
                      if f["severity"] == "red")
        want = sorted(e["id"] for e in exp["expected_reds"])
        print(f"[案例1 预期表] 红项 {reds}；预期 {want}；"
              f"{'全中' if reds == want else '有出入，如实看上面'}。"
              "异形板框无法检查如实标注；EDA GUI飞线截图待补")
    print("[案例2 AI板]", "待样本（见 cases/ai_board/README.md）"
          if not a.ai_board else "")
    if a.ai_board:
        board("案例2", a.ai_board)

    if a.public:
        exp = json.loads((HERE / "fault_injection" / "expected.json")
                         .read_text(encoding="utf-8"))
        p = exp["params"]
        snap, before = board("公开样本基线", a.public, a.pcb or p["pcb"])
        mut = run_mutation(snap, seed=20261219)
        print(f"[公开样本变异] {mut['mutants_total']} 个变异体，抓取率 "
              f"{mut['kill_rate']}，存活 {mut['survived']}（等价变异为主），"
              f"误红率 {mut['baseline']['false_red_rate']}")
        with tempfile.TemporaryDirectory() as tmp:
            inject(a.public, f"{tmp}/copy", p["lcsc"], p["net"],
                   p["power_net"], p["designator"], pcb=a.pcb or p["pcb"])
            _, after = board("案例3 故障注入副本", f"{tmp}/copy", a.pcb or p["pcb"])
        new = {f["id"]: f["severity"] for f in diff_checks(before, after)["new"]}
        want = {e["id"]: e["severity"] for e in exp["expected_new_findings"]}
        print(f"[案例3 预期表] 新增 {new}；预期 {want}；"
              f"{'全中' if new == want else '有出入，如实看上面'}。"
              "EDA真打开+validate待真机")
    else:
        print("[案例3 故障注入] 给 --public <公开样本工程> 才跑真注入；"
              "预期表 cases/fault_injection/expected.json")


if __name__ == "__main__":
    main()
