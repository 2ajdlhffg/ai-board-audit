import io, json, tempfile, unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from engine.cli import main
from engine.html_report import html_report
from engine.verdict import judge

ROOT = Path(__file__).parent.parent
EVIL = '<script>alert("x")</script><img src=x onerror=alert(1)>'


def fake(evil=False):
    msg = EVIL if evil else "网络 U6_3 连着 2 个焊盘却没有任何走线，疑似漏布线"
    checks = {"findings": [
        {"id": "no_copper:U6_3", "check": "no_copper", "severity": "red",
         "subject": "U6_3", "message": msg, "evidence": "焊盘 U6.3、U7.2，走线 0",
         "fix": "EDA 里高亮这个网络看飞线", "in_verdict": True},
        {"id": "edge:板框", "check": "edge", "severity": "unable",
         "subject": "板框", "message": "板框非矩形，铜距板边无法检查",
         "evidence": "outline=polygon", "fix": "靠原生 DRC", "in_verdict": True}],
        "stats": {}, "counts": {"red": 1, "unable": 1},
        "routed": True, "has_pcb": True, "note": "无数据标无法检查，不是通过"}
    snap = {"project": {"name": EVIL if evil else "测试板"},
            "selection": {"pcb_reason": "已布线"}}
    return snap, checks, judge(snap, checks)


class HtmlReport(unittest.TestCase):
    def test_verdict_stamp_reds_and_unchecked(self):
        page = html_report(*fake())
        self.assertIn("先别下单", page)          # 大章
        self.assertIn("1 条红项", page)           # 判决原文
        self.assertIn("U6_3", page)
        self.assertIn("去 EDA 哪里改", page)
        self.assertIn("查不了清单（全绿也不删）", page)
        self.assertIn("几何间距与短路", page)
        self.assertNotIn("http://", page)         # 无外部资源
        self.assertNotIn("https://", page)
        self.assertNotIn("<img", page)            # 无图优雅降级

    def test_escaping_blocks_injection(self):
        page = html_report(*fake(evil=True), lecture=EVIL)
        self.assertNotIn("<script>alert", page)
        self.assertNotIn("onerror=alert(1)>", page)
        self.assertIn("&lt;script&gt;", page)

    def test_board_image_embedded_base64(self):
        png = b"\x89PNG\r\n\x1a\n" + b"\x00" * 32
        page = html_report(*fake(), board_image=png)
        self.assertIn("data:image/png;base64,", page)

    def test_claims_section_rendered(self):
        outcome = {"model": {"vendor": "厂商", "name": "模型", "version": "v1"},
                   "metrics": {"claims_total": 2, "connection_claims": 1,
                               "verified": 1, "refuted": 1, "unverifiable": 0,
                               "inference": 0, "reconciliation_rate": 0.5,
                               "fabricated": 1, "wrong_connections": 0,
                               "wrong_other": 0, "should_have_refused": 0,
                               "inference_share": 0.0,
                               "component_coverage": 0.5,
                               "components_mentioned": 1,
                               "components_total": 2, "refusals": 0},
                   "results": [{"id": "c1", "type": "component_exists",
                                "text": "有 U99", "claim": {},
                                "verdict": "refuted", "evidence": None,
                                "truth": "原理图和 PCB 都没有 U99",
                                "note": None}],
                   "refusals": [], "schema_errors": []}
        page = html_report(*fake(), outcome=outcome)
        self.assertIn("AI 讲解对账", page)
        self.assertIn("被推翻", page)
        self.assertIn("没有 U99", page)

    def test_audit_course_board_html_three_reds_with_image(self):
        with tempfile.TemporaryDirectory() as tmp:
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                code = main(["audit", str(ROOT / "cases/course_board/project"),
                             "--out-dir", tmp])
            self.assertEqual(code, 1)
            page = (Path(tmp) / "判决报告.html").read_text(encoding="utf-8")
            self.assertIn("先别下单：3 条红项", page)
            for token in ("U6_3", "U9_3", "U15.4"):
                self.assertIn(token, page)
            self.assertIn("data:image/png;base64,", page)  # 自动嵌 board.png
            self.assertNotIn("https://", page)


if __name__ == "__main__":
    unittest.main()
