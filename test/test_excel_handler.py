
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock

from openpyxl import Workbook, load_workbook

from src.excel_handler import save_to_excel


class TestSaveToExcel(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def read_excel(self, output_path):
        workbook = load_workbook(output_path)

        try:
            sheet = workbook.active
            return sheet.title, list(sheet.values)

        finally:
            workbook.close()

    # 1. Save emails and phones together
    def test_save_emails_and_phones(self):
        emails = ["test@gmail.com", "user@yahoo.com"]
        phones = ["09123456789", "02112345678"]

        output_path = self.test_dir / "contacts.xlsx"

        save_to_excel(emails, phones, output_path)

        title, rows = self.read_excel(output_path)

        self.assertEqual(title, "Contacts")

        self.assertEqual(rows, [
            ("Type", "Value"),
            ("Email", "test@gmail.com"),
            ("Email", "user@yahoo.com"),
            ("Phone", "09123456789"),
            ("Phone", "02112345678")
        ])

    # 2. Save emails only
    def test_save_emails_only(self):
        emails = ["test@gmail.com", "user@yahoo.com"]

        output_path = self.test_dir / "emails.xlsx"

        save_to_excel(emails, [], output_path)

        _, rows = self.read_excel(output_path)

        self.assertEqual(rows, [
            ("Type", "Value"),
            ("Email", "test@gmail.com"),
            ("Email", "user@yahoo.com")
        ])

    # 3. Save phones only
    def test_save_phones_only(self):
        phones = ["09123456789", "02112345678"]

        output_path = self.test_dir / "phones.xlsx"

        save_to_excel([], phones, output_path)

        _, rows = self.read_excel(output_path)

        self.assertEqual(rows, [
            ("Type", "Value"),
            ("Phone", "09123456789"),
            ("Phone", "02112345678")
        ])

    # 4. Save empty lists
    def test_save_empty_lists(self):
        output_path = self.test_dir / "empty.xlsx"

        save_to_excel([], [], output_path)

        _, rows = self.read_excel(output_path)

        self.assertEqual(rows, [
            ("Type", "Value")
        ])

    # 5. Create output directory automatically
    def test_create_output_directory(self):
        output_path = self.test_dir / "output" / "contacts.xlsx"

        self.assertFalse(output_path.parent.exists())

        save_to_excel(["test@gmail.com"], [], output_path)

        self.assertTrue(output_path.parent.is_dir())
        self.assertTrue(output_path.is_file())

    # 6. Create nested parent directories
    def test_create_nested_directories(self):
        output_path = (
            self.test_dir / "folder1" / "folder2" /
            "output" / "contacts.xlsx"
        )

        save_to_excel([], [], output_path)

        self.assertTrue(output_path.parent.is_dir())
        self.assertTrue(output_path.is_file())

    # 7. Overwrite an existing Excel file
    def test_overwrite_existing_file(self):
        output_path = self.test_dir / "contacts.xlsx"

        old_workbook = Workbook()
        old_workbook.active.append(["Old", "Data"])
        old_workbook.save(output_path)
        old_workbook.close()

        save_to_excel(["new@gmail.com"], [], output_path)

        _, rows = self.read_excel(output_path)

        self.assertEqual(rows, [
            ("Type", "Value"),
            ("Email", "new@gmail.com")
        ])

    # 8. Check worksheet title
    def test_worksheet_title(self):
        output_path = self.test_dir / "contacts.xlsx"

        save_to_excel([], [], output_path)

        title, _ = self.read_excel(output_path)

        self.assertEqual(title, "Contacts")

    # 9. Check column headers
    def test_column_headers(self):
        output_path = self.test_dir / "contacts.xlsx"

        save_to_excel([], [], output_path)

        _, rows = self.read_excel(output_path)

        self.assertEqual(rows[0], ("Type", "Value"))

    # 10. Preserve input order
    def test_preserve_input_order(self):
        emails = [
            "third@gmail.com",
            "first@gmail.com",
            "second@gmail.com"
        ]

        phones = [
            "09350000000",
            "09120000000"
        ]

        output_path = self.test_dir / "contacts.xlsx"

        save_to_excel(emails, phones, output_path)

        _, rows = self.read_excel(output_path)

        self.assertEqual(rows[1:], [
            ("Email", "third@gmail.com"),
            ("Email", "first@gmail.com"),
            ("Email", "second@gmail.com"),
            ("Phone", "09350000000"),
            ("Phone", "09120000000")
        ])

    # 11. Preserve duplicate contacts
    def test_preserve_duplicate_contacts(self):
        emails = ["test@gmail.com", "test@gmail.com"]
        phones = ["09123456789", "09123456789"]

        output_path = self.test_dir / "contacts.xlsx"

        save_to_excel(emails, phones, output_path)

        _, rows = self.read_excel(output_path)

        self.assertEqual(rows, [
            ("Type", "Value"),
            ("Email", "test@gmail.com"),
            ("Email", "test@gmail.com"),
            ("Phone", "09123456789"),
            ("Phone", "09123456789")
        ])

    # 12. Return output path
    def test_return_output_path(self):
        output_path = self.test_dir / "contacts.xlsx"

        result = save_to_excel([], [], output_path)

        self.assertEqual(result, output_path)
        self.assertIsInstance(result, Path)

    # 13. Propagate saving errors and close workbook
    def test_close_workbook_when_save_fails(self):
        output_path = self.test_dir / "contacts.xlsx"

        mock_workbook = MagicMock()
        mock_sheet = MagicMock()

        mock_workbook.active = mock_sheet
        mock_workbook.save.side_effect = OSError("Saving failed")

        with patch(
            "src.excel_handler.Workbook",
            return_value=mock_workbook
        ):
            with self.assertRaises(OSError):
                save_to_excel(
                    ["test@gmail.com"],
                    ["09123456789"],
                    output_path
                )

        mock_workbook.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
