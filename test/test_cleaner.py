
import unittest

from src.cleaner import remove_contacts

class TestRemoveContacts(unittest.TestCase):

    # 1. Basic functionality

    def test_remove_single_email(self):
        text = "My email is mona@gmail.com"
        result = remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(result, "My email is ")

    def test_remove_single_phone(self):
        text = "Call me at 09123456789"
        result = remove_contacts(text, [], ["09123456789"])

        self.assertEqual(result, "Call me at ")

    def test_remove_email_and_phone(self):
        text = "Email: mona@gmail.com Phone: 09123456789"
        result = remove_contacts(
            text,
            ["mona@gmail.com"],
            ["09123456789"]
        )

        self.assertEqual(result, "Email:  Phone: ")

    # 2. Multiple contacts

    def test_remove_multiple_emails(self):
        text = "mona@gmail.com and test@yahoo.com"
        result = remove_contacts(
            text,
            ["mona@gmail.com", "test@yahoo.com"],
            []
        )

        self.assertEqual(result, " and ")

    def test_remove_multiple_phones(self):
        text = "09123456789 and 02112345678"
        result = remove_contacts(
            text,
            [],
            ["09123456789", "02112345678"]
        )

        self.assertEqual(result, " and ")

    def test_remove_multiple_contacts(self):
        text = (
            "Mona: mona@gmail.com, "
            "Phone: 09123456789, "
            "Other: test@yahoo.com"
        )

        result = remove_contacts(
            text,
            ["mona@gmail.com", "test@yahoo.com"],
            ["09123456789"]
        )

        self.assertEqual(
            result,
            "Mona: , Phone: , Other: "
        )

    # 3. Repeated contacts

    def test_remove_repeated_email(self):
        text = "mona@gmail.com is my email. Contact me at mona@gmail.com"

        result = remove_contacts(
            text,
            ["mona@gmail.com"],
            []
        )

        self.assertEqual(
            result,
            " is my email. Contact me at "
        )

    def test_remove_repeated_phone(self):
        text = "09123456789 or 09123456789"

        result = remove_contacts(
            text,
            [],
            ["09123456789"]
        )

        self.assertEqual(result, " or ")

    def test_remove_duplicate_contacts_in_lists(self):
        text = "mona@gmail.com 09123456789"

        result = remove_contacts(
            text,
            ["mona@gmail.com", "mona@gmail.com"],
            ["09123456789", "09123456789"]
        )

        self.assertEqual(result, " ")

    # 4. Empty inputs

    def test_empty_text(self):
        result = remove_contacts("", ["mona@gmail.com"], ["09123456789"])

        self.assertEqual(result, "")

    def test_empty_email_and_phone_lists(self):
        text = "This is a normal text."

        result = remove_contacts(text, [], [])

        self.assertEqual(result, text)

    def test_no_matching_contacts(self):
        text = "This text contains no contact information."

        result = remove_contacts(
            text,
            ["mona@gmail.com"],
            ["09123456789"]
        )

        self.assertEqual(result, text)

    def test_empty_string_in_contact_lists(self):
        text = "This is a normal text."

        result = remove_contacts(
            text,
            [""],
            [""]
        )

        self.assertEqual(result, text)

    # 5. Special characters

    def test_email_with_special_regex_characters(self):
        email = "mona.test+work@gmail.com"
        text = f"Contact: {email}"

        result = remove_contacts(text, [email], [])

        self.assertEqual(result, "Contact: ")

    def test_phone_with_special_characters(self):
        phone = "+98 (912) 345-6789"
        text = f"Phone: {phone}"

        result = remove_contacts(text, [], [phone])

        self.assertEqual(result, "Phone: ")

    def test_contact_containing_regex_metacharacters(self):
        contact = "user.name+test@example.com"
        text = f"Email: {contact}"

        result = remove_contacts(text, [contact], [])

        self.assertEqual(result, "Email: ")

    # 6. Overlapping contacts

    def test_overlapping_contacts(self):
        text = "1234"

        result = remove_contacts(
            text,
            ["123"],
            ["1234"]
        )

        self.assertEqual(result, "")

    def test_shorter_contact_inside_longer_contact(self):
        text = "123456789"

        result = remove_contacts(
            text,
            ["123"],
            ["123456789"]
        )

        self.assertEqual(result, "")

    # 7. Position handling

    def test_remove_contact_at_beginning(self):
        text = "mona@gmail.com is my email."

        result = remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(result, " is my email.")

    def test_remove_contact_at_end(self):
        text = "My email is mona@gmail.com"

        result = remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(result, "My email is ")

    def test_remove_contact_in_middle(self):
        text = "Hello mona@gmail.com how are you?"

        result = remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(result, "Hello  how are you?")

    def test_remove_adjacent_contacts(self):
        text = "mona@gmail.com09123456789"

        result = remove_contacts(
            text,
            ["mona@gmail.com"],
            ["09123456789"]
        )

        self.assertEqual(result, "")

    # 8. Preserve remaining content

    def test_preserve_whitespace(self):
        text = "Hello   mona@gmail.com   World"

        result = remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(result, "Hello      World")

    def test_preserve_newlines(self):
        text = "Hello\nmona@gmail.com\nWorld"

        result = remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(result, "Hello\n\nWorld")

    def test_preserve_unicode_text(self):
        text = "سلام mona@gmail.com خوبی؟"

        result = remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(result, "سلام  خوبی؟")

    # 9. Original text integrity

    def test_original_text_remains_unchanged(self):
        text = "Email: mona@gmail.com"
        original_text = text

        remove_contacts(text, ["mona@gmail.com"], [])

        self.assertEqual(text, original_text)

    def test_result_is_a_string(self):
        result = remove_contacts(
            "Email: mona@gmail.com",
            ["mona@gmail.com"],
            []
        )

        self.assertIsInstance(result, str)


if __name__ == "__main__":
    unittest.main()
