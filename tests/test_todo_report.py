import tempfile
import unittest
from pathlib import Path

from todo_report import render, scan


class ScanTest(unittest.TestCase):
    def test_finds_comments_and_skips_dependencies(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "a.py").write_text("x = 1  # TODO: rename\n", encoding="utf-8")
            Path(tmp, "node_modules").mkdir()
            Path(tmp, "node_modules", "b.js").write_text("// FIXME no\n", encoding="utf-8")
            self.assertEqual(scan(tmp), [("a.py", 1, "TODO", "rename")])

    def test_render_total(self):
        self.assertIn("Total: 0", render([]))


if __name__ == "__main__":
    unittest.main()
