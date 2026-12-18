
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from src.file_handler import read_file


class TestReadFile(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    # 1
    def test_read_valid_file(self):
        path = self.test_dir / "test.txt"
        path.write_text("Hello World", encoding="utf-8")

        self.assertEqual(read_file(path), "Hello World")

    # 2
    def test_read_using_string_path(self):
        path = self.test_dir / "test.txt"
        path.write_text("Python", encoding="utf-8")

        self.assertEqual(read_file(str(path)), "Python")

    # 3
    def test_read_using_path_object(self):
        path = self.test_dir / "test.txt"
        path.write_text("Python", encoding="utf-8")

        self.assertEqual(read_file(path), "Python")

    # 4
    def test_read_empty_file(self):
        path = self.test_dir / "empty.txt"
        path.write_text("", encoding="utf-8")

        self.assertEqual(read_file(path), "")

    # 5
    def test_read_persian_content(self):
        path = self.test_dir / "persian.txt"
        path.write_text("سلام دنیا", encoding="utf-8")

        self.assertEqual(read_file(path), "سلام دنیا")

    # 6
    def test_read_multiline_content(self):
        content = "Line 1\nLine 2\nLine 3"
        path = self.test_dir / "lines.txt"

        path.write_bytes(content.encode("utf-8"))

        self.assertEqual(read_file(path), content)

    # 7
    def test_preserve_newline_characters(self):
        path = self.test_dir / "newlines.txt"
        path.write_bytes(b"Line 1\r\nLine 2\n")

        self.assertEqual(
            read_file(path),
            "Line 1\r\nLine 2\n"
        )

    # 8
    def test_file_not_found(self):
        path = self.test_dir / "missing.txt"

        with redirect_stdout(StringIO()) as output:
            result = read_file(path)

        self.assertIsNone(result)
        self.assertIn("File does not exist", output.getvalue())

    # 9
    def test_permission_error(self):
        with patch(
            "builtins.open",
            side_effect=PermissionError("Access denied")
        ):
            with redirect_stdout(StringIO()) as output:
                result = read_file("protected.txt")

        self.assertIsNone(result)
        self.assertIn("Permission denied", output.getvalue())

    # 10
    def test_is_a_directory_error(self):
        with patch(
        "builtins.open",
        side_effect=IsADirectoryError("Is a directory")
        ):
            with redirect_stdout(StringIO()) as output:
                result = read_file("some_directory")

        self.assertIsNone(result)
        self.assertIn("directory", output.getvalue())

    # 11
    def test_unicode_decode_error(self):
        path = self.test_dir / "invalid.txt"
        path.write_bytes(b"\xff\xfe\xff")

        with redirect_stdout(StringIO()) as output:
            result = read_file(path)

        self.assertIsNone(result)
        self.assertIn("Unable to decode", output.getvalue())

    # 12
    def test_general_os_error(self):
        with patch(
            "builtins.open",
            side_effect=OSError("Disk error")
        ):
            with redirect_stdout(StringIO()) as output:
                result = read_file("test.txt")

        self.assertIsNone(result)
        self.assertIn("Disk error", output.getvalue())

    # 13
    def test_invalid_path_type(self):
        with self.assertRaises(TypeError):
            read_file(None)


if __name__ == "__main__":
    unittest.main()
