"""六项门禁与判决回归（合成快照；真板数字在 README 实测表）。"""
import copy
import unittest

from engine.checks import POWER_NET, run_checks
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
         "pins": [{"number": "1"}, {"number": "2"}]},
        {"designator": "C1", "device_title": "电容",
         "part": {"lcsc_part": "C9", "part_class": "基础库"},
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
                                 {"pad_number": "2", "net": "GND"}]},
                {"designator": "C1", "x": 700, "y": -500, "angle": 0,
                 "layer_id": 1, "footprint_title": "C0603", "pseudo": False,
                 "pads": [{"number": str(i), "x": 0, "y": 0,
                           "width": 20, "height": 20} for i in (1, 2)],
                 "connections": [{"pad_number": "1", "net": "3V3"},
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

    def test_candidate_board_three_holes(self):
        # 自有候选板实测打脸三洞的回归（样本未公开，这里用合成快照）：
        # ①不进 BOM 的占位件混进料种数 ②V33/VBUS_RAW 不认电源网
        # ③丝印写着 NOT FOR ORDER 工具不提醒
        s = copy.deepcopy(BASE)
        s["schematic"]["components"].append(
            {"designator": "TP1", "device_title": "占位",
             "part": {"lcsc_part": "C999", "part_class": "扩展库",
                      "add_into_bom": "no", "convert_to_pcb": "no"},
             "pins": []})
        c = run_checks(s)
        self.assertEqual(c["stats"]["part_kinds"]["extended"], 1)  # 不是 2
        self.assertEqual(c["stats"]["part_kinds"]["excluded_no_bom"], 1)

        for net in ("V33", "V18", "VBUS_RAW", "VBUS", "3V3_SYS", "+5V",
                    "-12V", "3.3V", "AGND", "AVDD", "VCC3V3", "VBAT", "GND"):
            self.assertTrue(POWER_NET.match(net), net)
        for net in ("USB_VBUS", "VBUS_SENSE", "5V_DET", "VREF", "LED_DATA",
                    "LDR_ADC", "BOOT_PULL", "U6_3", "SIG"):
            self.assertFalse(POWER_NET.match(net), net)
        s = copy.deepcopy(BASE)  # V33 整网细线要报黄，不再是盲区
        for t in s["pcb"]["tracks"]:
            if t["net"] == "3V3":
                t["net"], t["width"] = "V33", 6
        self.assertIn(("power_width", "yellow"), severities(s))

        s = copy.deepcopy(BASE)
        s["pcb"]["silk_strings"] = [
            {"text": "CANDIDATE NOT FOR ORDER", "font_size": 40,
             "stroke_width": 8},
            {"text": "J5 NOT FROZEN", "font_size": 40, "stroke_width": 8},
            {"text": "REV A 2026", "font_size": 40, "stroke_width": 8}]
        hits = [f for f in run_checks(s)["findings"]
                if f["check"] == "silk_warning"]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["severity"], "suspect")  # 提醒，不进判决
        self.assertFalse(hits[0]["in_verdict"])
        self.assertIn("NOT FOR ORDER", hits[0]["message"])

    def test_single_pad_and_layer_reach(self):
        # 自有课程板打脸两盲区（样本未公开，合成快照）：单焊盘网络
        # 飞线都不会生成；底层焊盘+铜全顶层+0 过孔有铜也断连
        s = copy.deepcopy(BASE)
        for i in range(2, 6):  # D2-D4 地脚接 GND，D5 孤立
            s["pcb"]["components"].append(
                {"designator": f"D{i}", "x": 500 + i * 100, "y": -700,
                 "angle": 0, "layer_id": 1, "footprint_title": "LED4P",
                 "pseudo": False, "pads": [],
                 "connections": [{"pad_number": "4",
                                  "net": "GND" if i < 5 else "D5_4"},
                                 {"pad_number": "1", "net": "3V3"}]})
        s["pcb"]["components"][0]["connections"].append(
            {"pad_number": "3", "net": "DLN1"})
        s["schematic"]["named_nets"].append("DLN1")
        c = run_checks(s)
        reds = [f for f in c["findings"] if f["check"] == "single_pad"
                and f["severity"] == "red"]
        self.assertEqual(len(reds), 1)
        self.assertIn("D5.4", reds[0]["message"])
        self.assertIn(("single_pad", "yellow"),
                      {(f["check"], f["severity"]) for f in c["findings"]})
        s["pcb"]["tracks"] = []  # 未布线照跑，布线前抓孤网
        self.assertIn(("single_pad", "red"), severities(s))

        s = copy.deepcopy(BASE)  # R1 翻到底层，铜全顶层、无过孔
        for tr in s["pcb"]["tracks"]:
            tr["layer_id"] = 1
        r1 = s["pcb"]["components"][1]
        r1["layer_id"] = 2
        for x in r1["connections"]:
            x["pad"] = {"layer_id": 1, "hole_width": None}
        self.assertIn(("layer_reach", "red"), severities(s))
        s["pcb"]["vias"] = [{"net": "SIG"}, {"net": "GND"}]
        self.assertNotIn(("layer_reach", "red"), severities(s))
        s["pcb"]["vias"] = []  # 通孔焊盘本身通两层，不报
        for x in r1["connections"]:
            x["pad"] = {"layer_id": 12, "hole_width": 30}
        self.assertNotIn(("layer_reach", "red"), severities(s))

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
