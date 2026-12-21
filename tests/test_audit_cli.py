import io, json, tempfile, unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from engine.cli import main

ROOT = Path(__file__).parent.parent

class AuditCli(unittest.TestCase):
    def test_audit_course_board_three_reds(self):
        with tempfile.TemporaryDirectory() as tmp:
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                code = main(["audit", str(ROOT/"cases/course_board/project"),
                             "--out-dir", tmp])
            self.assertEqual(code, 1)  # 有红=1，不是崩
            checks = json.loads((Path(tmp)/"checks.json").read_text(encoding="utf-8"))
            reds = [f for f in checks["findings"] if f["severity"]=="red"]
            self.assertEqual(len(reds), 3)
            for name in ("snapshot.json","pack.json","审板报告.md"):
                self.assertTrue((Path(tmp)/name).exists(), name)
    def test_audit_missing_project_exit2(self):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(main(["audit","/no/such/project"]), 2)
if __name__ == "__main__":
    unittest.main()
