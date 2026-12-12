
import re


def extract_emails(text):
    pattern = r'(?<![a-zA-Z0-9._%+-])[a-zA-Z0-9_%+-]+(?:\.[a-zA-Z0-9_%+-]+)*@[a-zA-Z0-9-]+(?:\.[a-zA-Z]{2,6})+(?![a-zA-Z0-9.-])'

    emails = re.findall(pattern, text)
    return emails
