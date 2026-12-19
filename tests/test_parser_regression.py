"""解析器回归测试（合成小工程；真实样本数字见 README 实测表，不在这里冒充）。"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.parse_eprj3 import _parse_path, build_snapshot  # noqa: E402


def rec(type_, id_=None, body=None, ticket=1):
    head = {"type": type_, "ticket": ticket}
    if id_:
        head["id"] = id_
    return json.dumps(head) + "||" + (json.dumps(body) if body is not None else "") + "|"


def make_project(root: Path):
    (root / "sch" / "S1").mkdir(parents=True)
    (root / "pcb").mkdir()
    (root / "demo.eprj3").write_text(json.dumps({"name": "demo", "profile": {
        "pcbs": {"p1": {"uuid": "p1", "title": "PCB1", "updateTime": 2},
                 "p2": {"uuid": "p2", "title": "PCB2", "updateTime": 3}}}}))
    sch = [
        rec("DOCHEAD", body={"docType": "DEVICE", "uuid": "d1"}),
        rec("META", "META", {"title": "R-10K", "attributes": {
            "Supplier Part": "C111", "Footprint": "f1", "Symbol": "s1"}}),
        rec("DOCHEAD", body={"docType": "SYMBOL", "uuid": "s1"}),
        rec("META", "META", {"title": "R"}),
        rec("PIN", "pin1", {"partId": "R.1"}),
        rec("ATTR", "a1", {"parentId": "pin1", "key": "Pin Number", "value": "1"}),
        rec("DOCHEAD", body={"docType": "SCH_PAGE", "uuid": "page1"}),
        rec("COMPONENT", "c1", {"partId": "R.1", "x": 10, "y": 20, "attrs": {}}),
        rec("ATTR", "a2", {"parentId": "c1", "key": "Designator", "value": "R1"}),
        rec("ATTR", "a3", {"parentId": "c1", "key": "Device", "value": "d1"}),
        # 覆盖层 C 号应压过器件库
        rec("ATTR", "a4", {"parentId": "c1", "key": "Supplier Part", "value": "C222"}),
        rec("COMPONENT", "gnd", {"partId": "GND", "attrs": {}}),  # 伪器件
        # 图框带 Designator「A」，靠 Title Block 属性过滤（课程板实测误红）
        rec("COMPONENT", "frame", {"partId": "A_A4", "attrs": {}}),
        rec("ATTR", "f1", {"parentId": "frame", "key": "Designator", "value": "A"}),
        rec("ATTR", "f2", {"parentId": "frame", "key": "Title Block", "value": "1"}),
        rec("ATTR", "f3", {"parentId": "frame", "key": "Unique ID",
                           "value": "frame_lib_1"}),
        rec("ATTR", "a5", {"parentId": "w1", "key": "NET", "value": "3V3"}),
    ]
    (root / "sch" / "S1" / "P1.esch2").write_text("\n".join(sch))
    pcb_head = [
        rec("DOCHEAD", body={"docType": "FOOTPRINT", "uuid": "f1"}),
        rec("META", "META", {"title": "R0603"}),
        rec("PAD", "pad1", {"num": "1", "centerX": 0, "centerY": 0, "layerId": 1,
                            "defaultPad": {"padType": "RECT", "width": 30, "height": 30}}),
    ]
    routed = pcb_head + [
        rec("DOCHEAD", body={"docType": "PCB", "uuid": "p1"}),
        rec("COMPONENT", "c1", {"x": 500, "y": -500, "layerId": 1, "angle": 450,
                                 "attrs": {"Unique ID": "u1"}}),
        rec("ATTR", "a2", {"parentId": "c1", "key": "Designator", "value": "R1",
                           "valueVisible": False}),
        rec("ATTR", "a3", {"parentId": "c1", "key": "Footprint", "value": "f1"}),
        rec("PAD_NET", '["PAD_NET","c1","1","pad1"]', {"padNet": "3V3"}),
        rec("LINE", "l1", {"netName": "3V3", "layerId": 1, "width": 16,
                           "startX": 0, "startY": 0, "endX": 300, "endY": -400}),
        rec("LINE", "dead", None, ticket=9),  # 墓碑
        # AI 板式板框：NORMAL + layerId 11，不是 BOARD_OUTLINE
        rec("POLY", "o1", {"layerId": 11, "polyType": "NORMAL",
                           "path": ["R", 0, 0, 3800, 1950, 0, 130]}),
    ]
    bare = [rec("DOCHEAD", body={"docType": "PCB", "uuid": "p2"}),
            rec("POLY", "o1", {"layerId": 11, "path": ["R", 0, 0, 1000, 1000, 0, 0]})]
    (root / "pcb" / "PCB1.epcb2").write_text("\n".join(routed))
    (root / "pcb" / "PCB2.epcb2").write_text("\n".join(bare))


class TestParser(unittest.TestCase):
    def test_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_project(root)
            snap = build_snapshot(root)
            self.assertEqual(snap["schema_version"], 1)
            sch = snap["schematic"]
            self.assertEqual(sch["component_count"], 1)
            self.assertEqual(sch["pseudo_components_skipped"], 2)  # 地符号+图框
            r1 = sch["components"][0]
            self.assertEqual(r1["part"]["lcsc_part"], "C222")  # 覆盖层优先
            self.assertEqual(r1["attribute_sources"]["Supplier Part"], "component_attr")
            self.assertEqual(r1["pins"][0]["number"], "1")
            # 未布线的 PCB2 更新时间更新，也不能被默认选中
            self.assertEqual(snap["pcb"]["title"], "PCB1")
            self.assertEqual(snap["pcb"]["outline"]["width_mm"], 96.52)
            self.assertEqual(snap["pcb"]["line_count"], 1)  # 墓碑不计数
            self.assertEqual(snap["pcb"]["tracks"][0]["length"], 500)
            comp = snap["pcb"]["components"][0]
            self.assertEqual(comp["angle"], 90)  # 角度归一化
            self.assertEqual(comp["connections"][0]["net"], "3V3")
            bare = [p for p in snap["pcbs"] if p["title"] == "PCB2"][0]
            self.assertIn("不适用", bare["applicability"])

    def test_paths(self):
        self.assertEqual(_parse_path(["CIRCLE", 0, 0, 500])["kind"], "circle")
        poly = _parse_path([0, 0, "L", 100, 0, 100, -50, 0, -50])
        self.assertEqual(poly["bbox"], [0, -50, 100, 0])

    def test_unknown_pcb_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_project(Path(tmp))
            with self.assertRaises(ValueError):
                build_snapshot(tmp, pcb="不存在")


if __name__ == "__main__":
    unittest.main()
