import unittest
from scripts.mirror_lists import assess, entries, run, approve, sha
from scripts import mirror_lists
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import json
class GuardTests(unittest.TestCase):
    def test_removed_and_replaced(self):
        old = {"domain:a.example", "domain:b.example"}
        self.assertEqual(assess(old, {"domain:a.example", "domain:fake.example"}), {
            "added": ["domain:fake.example"], "removed": ["domain:b.example"]})
    def test_addition_requires_review(self):
        self.assertEqual(assess({"a"}, {"a","b"}), {"added":["b"],"removed":[]})
    def test_unchanged(self):
        self.assertEqual(assess({"a","b"}, {"b","a"}), {"added":[],"removed":[]})

    def test_guarded_update(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "sources.json"
            manifest.write_text(json.dumps([{"path":"sample.txt","kind":"domain","url":"https://example.com/sample.txt"}]))
            accepted = root / "accepted/sample.txt"
            accepted.parent.mkdir()
            accepted.write_bytes(b"good.example\n")
            with patch.object(mirror_lists, "MIRRORS", root), patch.object(mirror_lists, "MANIFEST", manifest):
                with patch.object(mirror_lists, "fetch", return_value=b"fake.example\n"):
                    self.assertFalse(run("unused"))
                self.assertEqual(accepted.read_bytes(), b"good.example\n")
                pending = root / "pending/sample.txt"
                self.assertEqual(pending.read_bytes(), b"fake.example\n")
                report = json.loads((root / "review.json").read_text())
                self.assertEqual(report["sample.txt"]["removed"], ["domain:good.example"])
                with patch.object(mirror_lists, "fetch", return_value=b"<html>oops</html>"):
                    self.assertTrue(run("unused"))
                self.assertEqual(accepted.read_bytes(), b"good.example\n")
                self.assertEqual(pending.read_bytes(), b"fake.example\n")
                with self.assertRaises(ValueError):
                    approve("sample.txt", "bad-hash", "unused")
                approve("sample.txt", sha(b"fake.example\n"), "unused")
                self.assertEqual(accepted.read_bytes(), b"fake.example\n")
    def test_format_validation(self):
        for data, kind in [(b"", "domain"), (b"<html>", "domain"), (b"192.0.2.3/24", "ip"), (b"not srs", "srs")]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                entries(data, kind, "unused")
        self.assertEqual(entries(b"2001:db8::/32", "ip", "unused")[0], {"ip:2001:db8::/32"})

if __name__ == "__main__":
    unittest.main()
