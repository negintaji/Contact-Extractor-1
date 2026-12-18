
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from src.file_handler import get_file_content


class TestGetFileContent(unittest.TestCase):

    # 1
    @patch("builtins.input", return_value="test.txt")
    @patch("src.file_handler.read_file", return_value="Hello")
    def test_valid_file(self, mock_read, mock_input):
        result = get_file_content()

        self.assertEqual(result, "Hello")
        mock_read.assert_called_once_with("test.txt")

    # 2
    @patch("builtins.input", return_value="test.txt")
    @patch("src.file_handler.read_file", return_value="")
    def test_empty_file(self, mock_read, mock_input):
        result = get_file_content()

        self.assertEqual(result, "")
        mock_read.assert_called_once()

    # 3
    @patch("builtins.input", return_value="test.txt")
    @patch("src.file_handler.read_file", return_value="سلام")
    def test_persian_content(self, mock_read, mock_input):
        result = get_file_content()

        self.assertEqual(result, "سلام")

    # 4
    @patch("builtins.input", side_effect=["wrong.txt", "valid.txt"])
    @patch("src.file_handler.read_file", side_effect=[None, "Content"])
    def test_retry_after_invalid_path(self, mock_read, mock_input):
        with redirect_stdout(StringIO()):
            result = get_file_content()

        self.assertEqual(result, "Content")
        self.assertEqual(mock_input.call_count, 2)

    # 5
    @patch("builtins.input", side_effect=[
        "wrong1.txt",
        "wrong2.txt",
        "valid.txt"
    ])
    @patch("src.file_handler.read_file", side_effect=[
        None,
        None,
        "Success"
    ])
    def test_multiple_invalid_paths(self, mock_read, mock_input):
        with redirect_stdout(StringIO()):
            result = get_file_content()

        self.assertEqual(result, "Success")
        self.assertEqual(mock_input.call_count, 3)

    # 6
    # 6
@patch("builtins.input", side_effect=["", "valid.txt"])
@patch("src.file_handler.read_file", return_value="Content")
def test_empty_path_then_valid_path(self, mock_read, mock_input):

    with redirect_stdout(StringIO()):
        result = get_file_content()

    self.assertEqual(result, "Content")
    self.assertEqual(mock_input.call_count, 2)
    mock_read.assert_called_once_with("valid.txt")

    # 7
    @patch("builtins.input", return_value="test.txt")
    @patch(
        "src.file_handler.read_file",
        return_value="Line 1\nLine 2\nLine 3"
    )
    def test_read_multiline_content(self, mock_read, mock_input):

        result = get_file_content()

        expected = "Line 1\nLine 2\nLine 3"

        self.assertEqual(result, expected)

        mock_read.assert_called_once_with("test.txt")

    # 8
    @patch("builtins.input", side_effect=["first.txt", "second.txt"])
    @patch("src.file_handler.read_file", side_effect=[None, "Second"])
    def test_correct_path_is_used_on_retry(self, mock_read, mock_input):
        with redirect_stdout(StringIO()):
            result = get_file_content()

        self.assertEqual(result, "Second")

        self.assertEqual(
            [call.args[0] for call in mock_read.call_args_list],
            ["first.txt", "second.txt"]
        )

    # 9
    @patch("builtins.input", return_value="test.txt")
    @patch("src.file_handler.read_file", return_value="A" * 10000)
    def test_large_content(self, mock_read, mock_input):
        result = get_file_content()

        self.assertEqual(len(result), 10000)

    # 10
    @patch("builtins.input", side_effect=EOFError)
    def test_input_eof_error(self, mock_input):
        with self.assertRaises(EOFError):
            get_file_content()


if __name__ == "__main__":
    unittest.main()
