"""六项门禁与判决回归（合成快照；真板数字在 README 实测表）。"""
import copy
import unittest

from engine.checks import run_checks
from engine.verdict import diff_checks, judge

BASE = {
    "project": {"name": "合成板"}, "selection": {"pcb_reason": "测试"},
    "schematic": {"named_nets": ["3V3", "GND", "SIG"], "components": [
        {"designator": "U1", "device_title": "MCU",
         "part": {"lcsc_part": "C1", "part_class": "基础库"},
         "pins": [{"number": "1"}, {"number": "2"}, {"number": "3"}]},
        {"designator": "R1", "device_title": "电阻",
         "part": {"lcsc_part": "C2", "part_class": "扩展库",
                  "supplier_footprint": "0603"},
         "pins": [{"number": "1"}, {"number": "2"}]}]},
    "pcb": {"title": "PCB1", "pours": [], "layers": [], "silk_strings": [],
            "outline": {"kind": "rect", "bbox": [0, -1000, 2000, 0]},
            "tracks": [
                {"net": n, "width": 20, "length": 500,
                 "start": [500, -500], "end": [900, -500]}
                for n in ("3V3", "GND", "SIG")],
            "components": [
                {"designator": "U1", "x": 500, "y": -500, "angle": 0,
                 "layer_id": 1, "footprint_title": "QFN", "pseudo": False,
                 "pads": [{"number": str(i), "x": 0, "y": 0,
                           "width": 20, "height": 20} for i in (1, 2, 3)],
                 "connections": [{"pad_number": "1", "net": "3V3"},
                                 {"pad_number": "2", "net": "GND"},
                                 {"pad_number": "3", "net": "SIG"}]},
                {"designator": "R1", "x": 900, "y": -500, "angle": 0,
                 "layer_id": 1, "footprint_title": "R0603", "pseudo": False,
                 "pads": [{"number": str(i), "x": 0, "y": 0,
                           "width": 20, "height": 20} for i in (1, 2)],
                 "connections": [{"pad_number": "1", "net": "SIG"},
                                 {"pad_number": "2", "net": "GND"}]}]}}


def severities(snap):
    return {(f["check"], f["severity"]) for f in run_checks(snap)["findings"]}


class ChecksTest(unittest.TestCase):
    def test_clean_board_green_with_bounds(self):
        c = run_checks(copy.deepcopy(BASE))
        self.assertEqual(judge(BASE, c)["level"], "green_with_bounds")
        self.assertEqual(c["stats"]["part_kinds"]["extended"], 1)

    def test_each_gate_fires(self):
        s = copy.deepcopy(BASE)
        s["schematic"]["components"][1]["part"]["lcsc_part"] = None
        self.assertIn(("no_lcsc_part", "red"), severities(s))

        s = copy.deepcopy(BASE)
        s["pcb"]["tracks"] = [t for t in s["pcb"]["tracks"] if t["net"] != "SIG"]
        self.assertIn(("no_copper", "red"), severities(s))
        s["pcb"]["pours"] = [{"net": None, "layer_id": 1}]
        self.assertIn(("no_copper", "yellow"), severities(s))  # 说不准就降黄

        s = copy.deepcopy(BASE)
        for t in s["pcb"]["tracks"]:
            if t["net"] == "3V3":
                t["width"] = 6
        self.assertIn(("power_width", "yellow"), severities(s))

        s = copy.deepcopy(BASE)
        s["pcb"]["components"][1]["x"] = 2100  # 挪出板框
        self.assertIn(("edge", "red"), severities(s))

        s = copy.deepcopy(BASE)
        s["pcb"]["components"] = s["pcb"]["components"][:1]
        self.assertIn(("designators", "red"), severities(s))

        s = copy.deepcopy(BASE)
        s["pcb"]["components"][0]["pads"] = s["pcb"]["components"][0]["pads"][:2]
        self.assertIn(("pin_pad", "red"), severities(s))

    def test_unnamed_pad_net_no_copper(self):
        # 自动命名网（U1_3 这类）不在原理图命名网络里，漏布也要抓；
        # 单焊盘网不报。课程板灯链漏布实测后加的回归。
        s = copy.deepcopy(BASE)
        for c in s["pcb"]["components"]:
            for x in c["connections"]:
                if x["net"] == "SIG":
                    x["net"] = "U1_3"
        s["pcb"]["tracks"] = [t for t in s["pcb"]["tracks"] if t["net"] != "SIG"]
        s["pcb"]["components"][0]["connections"].append(
            {"pad_number": "3", "net": "LONELY"})
        hits = [f for f in run_checks(s)["findings"] if f["check"] == "no_copper"]
        self.assertEqual([(f["subject"], f["severity"]) for f in hits],
                         [("U1_3", "red")])
        self.assertIn("U1.3", hits[0]["evidence"])

    def test_unrouted_not_ready_and_diff(self):
        s = copy.deepcopy(BASE)
        s["pcb"]["tracks"] = []
        self.assertEqual(judge(s, run_checks(s))["level"], "not_ready")
        bad = copy.deepcopy(BASE)
        bad["schematic"]["components"][1]["part"]["lcsc_part"] = None
        d = diff_checks(run_checks(bad), run_checks(copy.deepcopy(BASE)))
        self.assertTrue(any(f["check"] == "no_lcsc_part" and
                            f["severity"] == "red" for f in d["fixed"]))


if __name__ == "__main__":
    unittest.main()
