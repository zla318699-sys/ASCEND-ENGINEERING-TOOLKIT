"""Regression tests for offline registry validation."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from verify_technical_tools import technical_tools

ROOT = Path(__file__).resolve().parents[1]


class TechnicalToolsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for folder in ("registries", "docs", "skills", "agents"):
            shutil.copytree(ROOT / folder, self.root / folder)

    def mutate(self, name, fn):
        p = self.root / "registries" / (name + ".json")
        data = json.loads(p.read_text("utf-8"))
        fn(data)
        p.write_text(json.dumps(data), "utf-8")

    def expect(self, fragment):
        self.assertTrue(any(fragment in e for e in technical_tools(self.root)))

    def test_valid(self):
        self.assertEqual(technical_tools(self.root), [])

    def test_duplicate_package(self):
        self.mutate("technical-tools", lambda d: d["entries"][1].update(package=d["entries"][0]["package"]))
        self.expect("duplicate repository or package")

    def test_missing_requested_tool(self):
        self.mutate("technical-tools", lambda d: d["entries"].pop())
        self.expect("requested repository/package set mismatch")

    def test_duplicate_repository(self):
        self.mutate("repositories", lambda d: d["entries"].append(dict(d["entries"][0])))
        self.expect("duplicate normalized")

    def test_unapproved_install(self):
        self.mutate("technical-tools", lambda d: d["entries"][0].update(install=True))
        self.expect("installation not authorized")

    def test_invalid_license_evidence(self):
        self.mutate("technical-tools", lambda d: d["entries"][0]["license_evidence"].update(blob_sha="invalid"))
        self.expect("invalid licence evidence")

    def test_unknown_task(self):
        self.mutate("technical-tools", lambda d: d["entries"][0].update(tasks=["99.99"]))
        self.expect("unknown or missing task")

    def test_unknown_skill(self):
        self.mutate("technical-tools", lambda d: d["entries"][0].update(skills=["not-a-skill"]))
        self.expect("unknown or missing skills")

    def test_unknown_agent(self):
        self.mutate("technical-tools", lambda d: d["entries"][0].update(agents=["not-an-agent"]))
        self.expect("unknown or missing agents")

    def test_missing_cross_reference(self):
        self.mutate("repositories", lambda d: next(e for e in d["entries"] if e["name"] == "motiondivision/motion").pop("technical_catalog"))
        self.expect("missing or inconsistent repository reference")


if __name__ == "__main__":
    unittest.main()
