
from pathlib import Path
import os
import tempfile



def read_file(file_path):

    try:
        with open(file_path, "r", encoding="utf-8", newline="") as file:
            return file.read()

    except FileNotFoundError:
        print("Error: File does not exist.")

    except PermissionError:
        print("Error: Permission denied.")

    except IsADirectoryError:
        print("Error: The given path is a directory.")

    except UnicodeDecodeError:
        print("Error: Unable to decode the file.")

    except OSError as error:
        print(f"Error opening file: {error}")

    return None


def get_file_content():

    while True:

        file_path = input("Enter file path: ").strip()

        if not file_path:
            print("Error: File path cannot be empty.")
            continue

        content = read_file(file_path)

        if content is not None:
            return content

        print("Please try again.\n")


def write_file(file_path, content):
    """
    Safely write content to a text file.
    Replace the original file only after successful writing.
    """

    file_path = Path(file_path)
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            dir=file_path.parent,
            delete=False
        ) as temp_file:

            temp_path = Path(temp_file.name)
            temp_file.write(content)

        os.replace(temp_path, file_path)

    except Exception:
        if temp_path is not None and temp_path.exists():
            temp_path.unlink()

        raise
    