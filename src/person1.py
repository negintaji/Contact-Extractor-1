
import re

def extract_emails(text):
    pattern = r'(?<![a-zA-Z0-9._%+-])[a-zA-Z0-9_%+-]+(?:\.[a-zA-Z0-9_%+-]+)*@[a-zA-Z0-9-]+(?:\.[a-zA-Z]{2,6})+(?![a-zA-Z0-9.-])'

    matches = list(re.finditer(pattern, text))

    emails = [match.group() for match in matches]

    return emails


#phone extractor



def extract_phones(text):
    pattern = (r'(?<!\d)\(0\d{2,3}\)[ -]?\d{7,8}(?!\d)'r'|(?<!\d)989\d{9}\+?(?!\d)'r'|(?<!\d)09\d{9}(?!\d)'r'|(?<!\d)0\d{2,3}[- ]?\d{7,8}(?!\d)')


    matches = list(re.finditer(pattern, text))

    phones = [match.group() for match in matches]

    return phones
