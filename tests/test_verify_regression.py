"""对账层回归测试（合成快照，不包装成检出率）。"""
import copy
import json
import pathlib
import unittest

from engine.verify_claims import explain_pack, verify

CASE = pathlib.Path(__file__).parent.parent / "cases" / "hallucination_injection"


class InjectionTest(unittest.TestCase):
    def setUp(self):
        self.snap = json.loads((CASE / "snapshot.synthetic.json").read_text("utf-8"))
        self.doc = json.loads((CASE / "injected_claims.json").read_text("utf-8"))
        self.out = verify(self.snap, self.doc)
        self.by_id = {r["id"]: r for r in self.out["results"]}

    def test_injected_all_red(self):
        for i in range(1, 9):
            self.assertEqual(self.by_id[f"x0{i}"]["verdict"], "refuted", f"x0{i}")
        self.assertEqual(self.by_id["x09"]["error_kind"], "should_refuse")

    def test_true_and_inference(self):
        self.assertEqual(self.by_id["t01"]["verdict"], "verified")
        self.assertEqual(self.by_id["t03"]["verdict"], "inference")
        m = self.out["metrics"]
        self.assertEqual(m["fabricated"], 4)
        self.assertEqual(m["wrong_connections"], 2)
        self.assertEqual(m["reconciliation_rate"], 0.2)  # 推断/无法核验不进分母

    def test_no_pcb_connection_unverifiable(self):
        snap = copy.deepcopy(self.snap); snap["pcb"] = None
        out = verify(snap, [{"type": "connection", "subject": "U1", "net": "3V3"}])
        self.assertEqual(out["results"][0]["verdict"], "unverifiable")

    def test_schema_errors_not_dropped(self):
        out = verify(self.snap, [{"type": "nope"}, {"type": "connection"}])
        self.assertEqual(len(out["schema_errors"]), 2)

    def test_pack_data_policy(self):
        pack = explain_pack(self.snap)
        self.assertIn("不是指令", pack["data_policy"])
        self.assertEqual(pack["components"][0]["connections"][0]["net"], "3V3")


if __name__ == "__main__":
    unittest.main()
