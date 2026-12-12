
import unittest
from src.person1 import extract_emails


class TestEmailExtractor(unittest.TestCase):

    def test_valid_emails(self):
        text = "Contact us at info@example.com and ali@gmail.com"
        result = extract_emails(text)

        self.assertEqual(
            result,
            ["info@example.com", "ali@gmail.com"]
        )

    def test_invalid_emails(self):
        text = "ali@@gmail.com user@.com ali@gmail"
        result = extract_emails(text)

        self.assertEqual(result, [])

    def test_invalid_email_inside_text(self):
        text = "wrongemail@domain.commmmm"
        result = extract_emails(text)

        self.assertEqual(result, [])

    def test_email_with_extra_dots(self):
        text = "user..name@gmail.com"
        result = extract_emails(text)

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
