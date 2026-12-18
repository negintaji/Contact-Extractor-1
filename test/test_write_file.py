
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from src.file_handler import write_file


class TestWriteFile(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    # 1
    def test_write_new_file(self):
        path = self.test_dir / "new.txt"

        write_file(path, "Hello")

        self.assertTrue(path.exists())
        self.assertEqual(path.read_text(encoding="utf-8"), "Hello")

    # 2
    def test_overwrite_existing_file(self):
        path = self.test_dir / "existing.txt"
        path.write_text("Old", encoding="utf-8")

        write_file(path, "New")

        self.assertEqual(path.read_text(encoding="utf-8"), "New")

    # 3
    def test_write_empty_content(self):
        path = self.test_dir / "empty.txt"

        write_file(path, "")

        self.assertTrue(path.exists())
        self.assertEqual(path.read_text(encoding="utf-8"), "")

    # 4
    def test_write_persian_content(self):
        path = self.test_dir / "persian.txt"

        write_file(path, "سلام دنیا")

        self.assertEqual(path.read_text(encoding="utf-8"), "سلام دنیا")

    # 5
    def test_write_multiline_content(self):
        path = self.test_dir / "lines.txt"
        content = "Line 1\nLine 2\nLine 3"

        write_file(path, content)

        self.assertEqual(path.read_text(encoding="utf-8"), content)

    # 6
    def test_write_large_content(self):
        path = self.test_dir / "large.txt"
        content = "A" * 1_000_000

        write_file(path, content)

        self.assertEqual(path.stat().st_size, 1_000_000)
        self.assertEqual(path.read_text(encoding="utf-8"), content)

    # 7
    def test_write_using_string_path(self):
        path = self.test_dir / "string.txt"

        write_file(str(path), "Content")

        self.assertEqual(path.read_text(encoding="utf-8"), "Content")

    # 8
    def test_write_using_path_object(self):
        path = self.test_dir / "path.txt"

        write_file(path, "Content")

        self.assertEqual(path.read_text(encoding="utf-8"), "Content")

    # 9
    def test_original_file_preserved_if_replace_fails(self):
        path = self.test_dir / "original.txt"
        path.write_text("Original", encoding="utf-8")

        with patch(
            "src.file_handler.os.replace",
            side_effect=OSError("Replace failed")
        ):
            with self.assertRaises(OSError):
                write_file(path, "New content")

        self.assertEqual(
            path.read_text(encoding="utf-8"),
            "Original"
        )

    # 10
    def test_temporary_file_removed_after_replace_failure(self):
        path = self.test_dir / "original.txt"
        path.write_text("Original", encoding="utf-8")

        with patch(
            "src.file_handler.os.replace",
            side_effect=OSError("Replace failed")
        ):
            with self.assertRaises(OSError):
                write_file(path, "New")

        self.assertEqual(list(self.test_dir.iterdir()), [path])

    # 11
    def test_permission_error_during_replace(self):
        path = self.test_dir / "test.txt"
        path.write_text("Original", encoding="utf-8")

        with patch(
            "src.file_handler.os.replace",
            side_effect=PermissionError("Access denied")
        ):
            with self.assertRaises(PermissionError):
                write_file(path, "New")

        self.assertEqual(path.read_text(encoding="utf-8"), "Original")
        self.assertEqual(list(self.test_dir.iterdir()), [path])

    # 12
    def test_file_not_found_during_replace(self):
        path = self.test_dir / "test.txt"

        with patch(
            "src.file_handler.os.replace",
            side_effect=FileNotFoundError("Not found")
        ):
            with self.assertRaises(FileNotFoundError):
                write_file(path, "New")

        self.assertFalse(path.exists())
        self.assertEqual(list(self.test_dir.iterdir()), [])

    # 13
    def test_missing_parent_directory(self):
        path = self.test_dir / "missing" / "test.txt"

        with self.assertRaises(FileNotFoundError):
            write_file(path, "Content")

        self.assertFalse(path.exists())

    # 14
    def test_destination_is_directory(self):
        path = self.test_dir / "folder"
        path.mkdir()

        with self.assertRaises(OSError):
            write_file(path, "Content")

        self.assertTrue(path.is_dir())
        self.assertEqual(list(self.test_dir.iterdir()), [path])

    # 15
    def test_temp_file_created_in_same_directory(self):
        path = self.test_dir / "test.txt"
        original_replace = __import__(
            "os"
        ).replace

        def check_replace(source, destination):
            self.assertEqual(
                Path(source).parent,
                Path(destination).parent
            )
            original_replace(source, destination)

        with patch(
            "src.file_handler.os.replace",
            side_effect=check_replace
        ):
            write_file(path, "Content")

        self.assertEqual(path.read_text(encoding="utf-8"), "Content")

    # 16
    def test_temp_file_creation_error(self):
        path = self.test_dir / "test.txt"

        with patch(
            "src.file_handler.tempfile.NamedTemporaryFile",
            side_effect=OSError("Cannot create temporary file")
        ):
            with self.assertRaises(OSError):
                write_file(path, "Content")

        self.assertFalse(path.exists())
        self.assertEqual(list(self.test_dir.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
