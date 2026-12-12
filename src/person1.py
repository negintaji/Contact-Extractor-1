
import re


def extract_emails(text):
    pattern = r'(?<![a-zA-Z0-9._%+-])[a-zA-Z0-9_%+-]+(?:\.[a-zA-Z0-9_%+-]+)*@[a-zA-Z0-9-]+(?:\.[a-zA-Z]{2,6})+(?![a-zA-Z0-9.-])'

    emails = re.findall(pattern, text)
    return emails




#phone extractor



def extract_phones(text):
    pattern = r'(?<!\d)\(0\d{2,3}\)[ -]?\d{7,8}(?!\d)|(?<!\d)(?:\+98|0)9\d{9}(?!\d)|(?<!\d)989\d{9}\+?(?!\d)|(?<!\d)0\d{2,3}[- ]?\d{7,8}(?!\d)'

    phones = re.findall(pattern, text)
    return phones
