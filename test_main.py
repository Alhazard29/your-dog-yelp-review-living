"""Tests for main.py (stdlib only, Python 3.13)."""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class TestEntry(unittest.TestCase):
    def test_line_within_limit(self):
        self.assertLessEqual(len(main.LINE), main.MAX_CHARS)
        self.assertEqual(len(main.LINE), 164)

    def test_validate_accepts_line(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_validate_rejects_too_long(self):
        with self.assertRaises(ValueError):
            main.validate("x" * 200)

    def test_validate_rejects_multiline(self):
        with self.assertRaises(ValueError):
            main.validate("one\ntwo")

    def test_validate_rejects_blank(self):
        with self.assertRaises(ValueError):
            main.validate("   ")

    def test_main_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "entry.txt")
            main.OUTPUT_PATH = target
            try:
                main.main()
            finally:
                main.OUTPUT_PATH = "/output/entry.txt"
            with open(target, encoding="utf-8") as f:
                content = f.read()
            self.assertEqual(content, main.LINE + "\n")
            self.assertEqual(oct(os.stat(target).st_mode & 0o777), "0o644")


if __name__ == "__main__":
    unittest.main()
