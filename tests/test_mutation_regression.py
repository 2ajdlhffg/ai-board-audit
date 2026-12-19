"""变异测试回归：种子可复现、误红率与抓取率一起报、等价变异不藏。"""
import json
import unittest
from pathlib import Path

from engine.mutation import run_mutation
from engine.verify_claims import verify

SNAP = json.loads((Path(__file__).parent.parent / "cases" /
                   "hallucination_injection" / "snapshot.synthetic.json")
                  .read_text(encoding="utf-8"))


class MutationTest(unittest.TestCase):
    def test_seed_reproducible(self):
        a, b = run_mutation(SNAP, seed=42), run_mutation(SNAP, seed=42)
        self.assertEqual(a["kill_rate"], b["kill_rate"])
        self.assertEqual([r["mutant"] for r in a["survivors"]],
                         [r["mutant"] for r in b["survivors"]])

    def test_false_red_reported(self):
        r = run_mutation(SNAP, seed=42)
        self.assertEqual(r["baseline"]["false_red_rate"], 0.0)
        self.assertGreater(r["mutants_total"], 0)
        self.assertEqual(r["killed"] + r["survived"] + r["unverifiable"],
                         r["mutants_total"])

    def test_mutation_found_bugs_stay_fixed(self):
        # 引脚表齐全却报不存在的脚 = 假话；引脚名不许子串蒙混
        out = verify(SNAP, {"claims": [
            {"type": "pin_name", "subject": "U1", "pin": "47", "value": "VCC"},
            {"type": "pin_name", "subject": "U1", "pin": "9", "value": "VC"}]})
        self.assertEqual([r["verdict"] for r in out["results"]],
                         ["refuted", "refuted"])


if __name__ == "__main__":
    unittest.main()
