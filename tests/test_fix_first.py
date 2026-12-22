"""先修清单回归：同类型不等于同根因，合并不许静默吞条。

来历：课程板 3 红（U6_3、U9_3 两处漏布 + U15.4 单焊盘）旧逻辑同
check 合并，先修清单只出 2 条，照清单修会漏掉 U9_3。
"""
import unittest

from engine.html_report import html_report
from engine.verdict import judge, verdict_report

SNAP = {"project": {"name": "测试板"}, "selection": {"pcb_reason": "测试"}}


def finding(check, subject, severity="red"):
    return {"id": f"{check}:{subject}", "check": check, "severity": severity,
            "subject": subject, "message": f"{subject} 有问题",
            "evidence": "证据", "fix": "在 EDA 里改", "in_verdict": True}


def checks(findings):
    return {"findings": findings, "stats": {}, "routed": True, "has_pcb": True}


class FixFirst(unittest.TestCase):
    def test_three_reds_same_type_not_merged(self):
        v = judge(SNAP, checks([finding("no_copper", "U6_3"),
                                finding("no_copper", "U9_3"),
                                finding("single_pad", "U15.4")]))
        self.assertEqual([f["subject"] for f in v["fix_first"]],
                         ["U6_3", "U9_3", "U15.4"])
        self.assertTrue(all(f["same_type_extra"] == 0 for f in v["fix_first"]))

    def test_over_three_merges_with_extra_count(self):
        fs = [finding("no_copper", f"N{i}") for i in range(5)]
        fs += [finding("single_pad", "U15.4")]
        v = judge(SNAP, checks(fs))
        self.assertEqual(len(v["fix_first"]), 2)
        self.assertEqual(v["fix_first"][0]["same_type_extra"], 4)
        self.assertIn("另有 4 条同类", v["fix_first"][0]["fix_first_note"])
        self.assertIn("另有 4 条同类", verdict_report(SNAP, checks(fs), v))
        self.assertIn("另有 4 条同类", html_report(SNAP, checks(fs), v))

    def test_over_three_types_reports_unlisted(self):
        fs = [finding(c, f"S{i}") for i, c in enumerate(
            ["no_copper", "single_pad", "edge", "no_lcsc_part", "pin_pad"])]
        v = judge(SNAP, checks(fs))
        self.assertEqual(len(v["fix_first"]), 3)
        self.assertIn("另有 2 类、2 条", v["fix_first_more"])

    def test_yellows_never_displace_reds(self):
        v = judge(SNAP, checks([finding("no_copper", "A"),
                                finding("no_copper", "B"),
                                finding("no_copper", "C"),
                                finding("power_width", "VCC", "yellow")]))
        self.assertEqual([f["subject"] for f in v["fix_first"]],
                         ["A", "B", "C"])


if __name__ == "__main__":
    unittest.main()
