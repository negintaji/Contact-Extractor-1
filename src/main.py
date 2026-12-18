
from pathlib import Path

from src.file_handler import read_file, write_file
from src.person1 import extract_emails, extract_phones
from src.cleaner import remove_contacts
from src.excel_handler import save_to_excel


def main():

    # Get the TXT file path
    while True:
        file_path = input("Enter TXT file path: ").strip()

        if not file_path:
            print("Error: File path cannot be empty.")
            continue

        text = read_file(file_path)

        if text is not None:
            break

        print("Please try again.\n")

    # Extract emails and phone numbers
    emails = extract_emails(text)
    phones = extract_phones(text)

    # Display extraction report
    print("\n========== Extraction Report ==========")

    print(f"\nTotal emails found: {len(emails)}")
    for email in emails:
        print(email)

    print(f"\nTotal phone numbers found: {len(phones)}")
    for phone in phones:
        print(phone)

    # Save contacts to Excel
    output_path = Path(__file__).resolve().parent.parent / "output" / "contacts.xlsx"

    try:
        save_to_excel(emails, phones, output_path)
        print(f"\nExcel file saved successfully: {output_path}")

    except Exception as error:
        print(f"\nError saving Excel file: {error}")
        print("Original TXT file was not changed.")
        return

    # Remove extracted contacts from original TXT file
    cleaned_text = remove_contacts(text, emails, phones)

    try:
        write_file(file_path, cleaned_text)
        print("Original TXT file cleaned successfully.")

    except Exception as error:
        print(f"Error updating original TXT file: {error}")
        print("The Excel file was saved, but the TXT file was not updated.")
        return

    print("\nProject finished successfully!")


if __name__ == "__main__":
    main()
