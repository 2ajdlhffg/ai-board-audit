"""记录日志回归测试（合成小文件，不冒充真实工程检出率）。"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.records import read_documents  # noqa: E402


def write(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".epcb2", delete=False, encoding="utf-8")
    f.write(text)
    f.close()
    return f.name


class TestRecordLog(unittest.TestCase):
    def test_tombstone_and_ticket(self):
        path = write(
            '{"type":"DOCHEAD"}||{"docType":"PCB","uuid":"u1"}|\n'
            '{"type":"LINE","ticket":1,"id":"a"}||{"width":10}|\n'
            '{"type":"LINE","ticket":3,"id":"a"}||{"width":30}|\n'   # 新版胜
            '{"type":"LINE","ticket":2,"id":"a"}||{"width":99}|\n'   # 旧版不回滚
            '{"type":"LINE","ticket":4,"id":"b"}||{"width":8}|\n'
            '{"type":"LINE","ticket":5,"id":"b"}|||\n'                # 墓碑删 b
            '{"type":"LINE","ticket":6,"id":"c"}||{"width":12}\n'     # 无行尾 |
        )
        (doc,) = read_documents(path)
        lines = {r.id: r.body["width"] for r in doc.of_type("LINE")}
        self.assertEqual(lines, {"a": 30, "c": 12})
        self.assertEqual(doc.tombstones, 1)

    def test_opaque_ids_and_missing_ticket(self):
        path = write(
            '{"type":"DOCHEAD"}||{"docType":"PCB","uuid":"u1"}|\n'
            '{"type":"PAD_NET","id":"[\\"PAD_NET\\",\\"e0\\",\\"2\\",\\"e12\\"]"}||{"padNet":"+5V"}|\n'
            '{"type":"STRING","id":"s"}||{"text":"a||b"}|\n'
        )
        (doc,) = read_documents(path)
        self.assertEqual(len(doc.of_type("PAD_NET")), 1)
        self.assertEqual(doc.of_type("STRING")[0].body["text"], "a||b")

    def test_delete_doc_and_multi_doc(self):
        path = write(
            '{"type":"DOCHEAD"}||{"docType":"SYMBOL","uuid":"s1"}|\n'
            '{"type":"DELETE_DOC","ticket":9,"id":"x"}||{}|\n'
            '{"type":"DOCHEAD"}||{"docType":"PCB","uuid":"p1"}|\n'
            '{"type":"CANVAS","id":"CANVAS"}||{}|\n'
        )
        docs = read_documents(path)
        self.assertEqual([d.uuid for d in docs], ["p1"])


if __name__ == "__main__":
    unittest.main()
