
from pathlib import Path
from openpyxl import Workbook


def save_to_excel(emails, phones, output_path):

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    workbook = Workbook()

    try:
        sheet = workbook.active
        sheet.title = "Contacts"

        sheet.append(["Type", "Value"])

        for email in emails:
            sheet.append(["Email", email])

        for phone in phones:
            sheet.append(["Phone", phone])

        workbook.save(output_path)

    finally:
        workbook.close()

    return output_path
