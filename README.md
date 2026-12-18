# Contact Extractor 📇

A modular Python application for extracting email addresses and phone numbers from text files, exporting contact information to Excel, and cleaning the original files.

This project was developed as the final project of the AIM Academy Summer Bootcamp, instructed by [Daniyal Iranmehr](https://github.com/Daniyaliranmehr). It was completed collaboratively by [Mona Mohammadi](https://github.com/MonaMohammadi-py) and [Negin Taji](https://github.com/negintaji).

---

## Overview

**Contact Extractor** automates the process of finding and organizing contact information in text files.

Using Python's Regular Expression (Regex) capabilities, the application identifies valid email addresses and phone numbers in different formats. The extracted information is then organized into an Excel spreadsheet, making it easier to review, manage, and reuse.

In addition to extracting contacts, the application cleans the original text file by removing the extracted email addresses and phone numbers while preserving the rest of its content.

The project follows a modular architecture, separating file operations, contact extraction, data cleaning, Excel generation, and reporting into independent modules.

## Features

- **Flexible File Input:** Accepts file names and paths provided by the user.
- **File Error Handling:** Handles missing files, invalid paths, and file access errors.
- **Email Extraction:** Identifies valid email addresses using Regular Expressions.
- **Phone Number Extraction:** Recognizes multiple phone number formats, including Iranian mobile and landline numbers.
- **Contact Validation:** Filters out invalid email addresses and phone numbers.
- **Extraction Report:** Displays the total number of extracted contacts and lists all identified email addresses and phone numbers.
- **Excel Export:** Saves extracted contacts in an organized `.xlsx` spreadsheet using OpenPyXL.
- **Automatic Text Cleaning:** Removes extracted contact information from the original text file while preserving the remaining content.
- **Safe Operation Order:** Updates the original text file only after successfully saving the extracted contacts to Excel.
- **Exception Handling:** Uses exception handling to manage potential errors during execution.
- **Unit Testing:** Includes automated tests to verify the behavior of individual components.

## Project Workflow

The application follows this sequence:

1. Requests a text file path from the user.
2. Reads the file content.
3. Extracts valid email addresses and phone numbers using Regex.
4. Generates and displays a contact report.
5. Exports the extracted information to an Excel spreadsheet.
6. Removes the extracted contacts from the original text file, but only after the Excel export succeeds.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python 3 | Core application development |
| `re` | Regular Expression pattern matching |
| `pathlib` | File and directory path management |
| `openpyxl` | Excel spreadsheet creation and management |
| `unittest` | Automated testing |

## Project Structure

```text
Contact-Extractor-1/
│
├── output/
│   └── contacts.xlsx
│
├── src/
│   ├── cleaner.py
│   ├── excel_handler.py
│   ├── file_handler.py
│   ├── main.py
│   ├── person1.py
│   └── report.py
│
├── test/
│   ├── test_cleaner.py
│   ├── test_email.py
│   ├── test_excel_handler.py
│   ├── test_get_file_content.py
│   ├── test_phone.py
│   ├── test_read_file.py
│   └── test_write_file.py
│
├── .gitignore
├── requirements.txt
├── sample.txt
└── README.md
```

### Module Description

| Module | Description |
| --- | --- |
| `main.py` | Application entry point. Coordinates the overall extraction and cleaning workflow. |
| `file_handler.py` | Handles reading and writing text files and obtaining file paths from the user. |
| `person1.py` | Contains Regex-based functions for extracting valid email addresses and phone numbers. |
| `cleaner.py` | Removes extracted contact information from the original text while preserving other content. |
| `excel_handler.py` | Creates and saves an Excel spreadsheet containing the extracted contacts. |
| `report.py` | Formats and displays the extraction results in the console. |

### Test Files

| Test File | Description |
| --- | --- |
| `test_cleaner.py` | Tests the contact removal functionality and preservation of unrelated text. |
| `test_email.py` | Tests email extraction and validation, including valid and invalid email addresses. |
| `test_phone.py` | Tests phone number extraction and validation across different formats. |
| `test_excel_handler.py` | Tests Excel file creation, exported data, and spreadsheet structure. |
| `test_get_file_content.py` | Tests obtaining file content through user-provided paths and handling invalid input. |
| `test_read_file.py` | Tests reading text files under different conditions. |
| `test_write_file.py` | Tests writing content to text files. |

## Installation

### Prerequisites

- Python 3.10 or later
- pip (Python package installer)

### 1. Clone the Repository

```bash
git clone https://github.com/negintaji/Contact-Extractor-1.git
```

### 2. Navigate to the Project Directory

```bash
cd Contact-Extractor-1
```

### 3. Install Dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the application from the project's root directory:

```bash
python -m src.main
```

Enter the path of the text file when prompted.

For example:

```text
Enter the file path: sample.txt
```

The application will process the file and display the extraction report.

## Example

### Input

Consider the following text file:

```text
Hello,

For more information, contact us at info@example.com
or call our office at 021-12345678.

You can also reach our sales team at sales@example.com
or call 09123456789.

Thank you for your interest!
```

### Console Output

```text
=============================================
              CONTACT REPORT
=============================================

Emails found: 2
1. info@example.com
2. sales@example.com

Phone numbers found: 2
1. 021-12345678
2. 09123456789

=============================================
```

### Excel Output

The extracted contacts are saved in:

```text
output/contacts.xlsx
```

The spreadsheet contains two columns:

| Type | Value |
| --- | --- |
| Email | info@example.com |
| Email | sales@example.com |
| Phone | 021-12345678 |
| Phone | 09123456789 |

### Cleaned Text File

After the Excel file has been successfully created, the extracted contact information is removed from the original text file.

The remaining content looks like this:

```text
Hello,

For more information, contact us at
or call our office at .

You can also reach our sales team at
or call .

Thank you for your interest!
```

The original text structure and all unrelated content are preserved.

## Testing

The project uses Python's built-in `unittest` framework to verify the correctness of its components.

To run the complete test suite, execute the following command from the project root:

```bash
python -m unittest discover -s test -v
```

The test suite covers:

- Valid and invalid email addresses.
- Different valid phone number formats.
- Invalid phone number patterns.
- Empty files and files without contact information.
- Invalid and missing file paths.
- Correct removal of extracted contacts.
- Preservation of unrelated text.
- Successful Excel file creation.
- Correct Excel column structure and exported values.
- File reading and writing operations.
- Error handling and retry behavior.

## Team

Developed collaboratively by:

- **Mona Mohammadi** — [GitHub](https://github.com/MonaMohammadi-py)
- **Negin Taji** — [GitHub](https://github.com/negintaji)

## Acknowledgements

Special thanks to [Daniyal Iranmehr](https://github.com/Daniyaliranmehr) and AIM Academy for providing the learning environment and opportunity to develop this project as part of the Summer Bootcamp.
