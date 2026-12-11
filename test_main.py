"""Verifier tests for main.py: the dog's one-line Yelp review.

Run with:  python3.13 -m unittest -v test_main

The tests never touch /output: main() is pointed at a temporary folder.
"""

import ast
import os
import stat
import sys
import tempfile
import unittest

import main

EXPECTED = (
    "\u2605\u2605\u2605\u2605\u2605 New human moved in: she smells like lavender, "
    "feeds me from her plate, and he has never been happier. "
    "I have filed to keep her. He can stay too, on probation."
)


class LineTests(unittest.TestCase):
    def test_line_is_the_agreed_text(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_line_fits_the_limit(self):
        self.assertEqual(len(main.LINE), 164)
        self.assertLessEqual(len(main.LINE), main.MAX_CHARS)
        self.assertEqual(main.MAX_CHARS, 199)

    def test_line_is_one_line_with_no_stray_space(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertEqual(main.LINE, main.LINE.strip())
        self.assertNotIn("  ", main.LINE)

    def test_line_reads_as_a_five_star_review(self):
        self.assertTrue(main.LINE.startswith("\u2605" * 5 + " "))
        self.assertEqual(main.LINE.count("\u2605"), 5)
        self.assertTrue(main.LINE.endswith("on probation."))


class ValidateTests(unittest.TestCase):
    def test_accepts_the_line_unchanged(self):
        self.assertIs(main.validate(main.LINE), main.LINE)

    def test_rejects_blank(self):
        for bad in ("", "   ", "\t"):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_rejects_more_than_one_line(self):
        for bad in ("good dog\nbad dog", "good dog\rbad dog"):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_rejects_a_space_at_either_end(self):
        for bad in (" good dog", "good dog ", "\tgood dog"):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_rejects_what_is_not_text(self):
        for bad in (None, 5, b"good dog"):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_limit_is_inclusive(self):
        self.assertEqual(main.validate("w" * 199), "w" * 199)
        with self.assertRaises(ValueError):
            main.validate("w" * 200)


class WriteTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.saved = main.OUTPUT_PATH
        main.OUTPUT_PATH = os.path.join(self.folder.name, "entry.txt")
        self.addCleanup(setattr, main, "OUTPUT_PATH", self.saved)

    def read_bytes(self):
        with open(main.OUTPUT_PATH, "rb") as handle:
            return handle.read()

    def test_default_path_is_the_grader_output(self):
        self.assertEqual(self.saved, "/output/entry.txt")

    def test_writes_the_line_and_one_newline_as_utf8(self):
        main.main()
        self.assertEqual(self.read_bytes(), (EXPECTED + "\n").encode("utf-8"))

    def test_two_runs_give_the_same_bytes(self):
        main.main()
        first = self.read_bytes()
        main.main()
        self.assertEqual(self.read_bytes(), first)

    def test_file_is_readable_by_every_user(self):
        main.main()
        mode = stat.S_IMODE(os.stat(main.OUTPUT_PATH).st_mode)
        self.assertEqual(mode, 0o644)

    def test_output_folder_mode_is_left_alone(self):
        os.chmod(self.folder.name, 0o777)
        before = stat.S_IMODE(os.stat(self.folder.name).st_mode)
        main.main()
        after = stat.S_IMODE(os.stat(self.folder.name).st_mode)
        self.assertEqual(before, after)

    def test_a_mode_it_may_not_set_does_not_fail_the_run(self):
        real_chmod = os.chmod

        def refuse(path, mode):
            raise PermissionError("not the owner")

        os.chmod = refuse
        self.addCleanup(setattr, os, "chmod", real_chmod)
        main.main()
        self.assertEqual(self.read_bytes(), (EXPECTED + "\n").encode("utf-8"))

    def test_only_entry_txt_is_written(self):
        main.main()
        self.assertEqual(os.listdir(self.folder.name), ["entry.txt"])


class SourceTests(unittest.TestCase):
    def test_imports_only_the_standard_library_os_module(self):
        with open(main.__file__, "r", encoding="utf-8") as handle:
            tree = ast.parse(handle.read())
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                names.add((node.module or "").split(".")[0])
        self.assertEqual(names, {"os"})
        self.assertTrue(names <= set(sys.stdlib_module_names))


if __name__ == "__main__":
    unittest.main()
