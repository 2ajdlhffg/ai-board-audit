"""社区案例库登记纪律回归：无来源/无授权/冒充已审必须被拦。"""
import copy
import importlib.util
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "audit_registry",
    Path(__file__).parent.parent / "cases" / "community_boards"
    / "audit_registry.py")
mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mod)


class CommunityRegistryTest(unittest.TestCase):
    def setUp(self):
        self.reg = mod.load_registry()

    def test_registry_valid_and_honest(self):
        self.assertEqual(mod.validate(self.reg), [])
        self.assertGreaterEqual(len(self.reg["boards"]), 8)
        for b in self.reg["boards"]:
            self.assertTrue(b["license_stated"])
            self.assertTrue(b["url"].startswith("https://oshwhub.com/"))

    def test_missing_license_blocked(self):
        reg = copy.deepcopy(self.reg)
        reg["boards"][0]["license_stated"] = ""
        self.assertTrue(any("license" in p for p in mod.validate(reg)))

    def test_fake_audited_blocked(self):
        reg = copy.deepcopy(self.reg)
        reg["boards"][0]["status"] = "已审全绿"
        self.assertTrue(any("无审计记录" in p for p in mod.validate(reg)))


if __name__ == "__main__":
    unittest.main()
