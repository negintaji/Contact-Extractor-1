import re

#cleaner for after extractions
def remove_contacts(text, emails, phones):

    contacts = set(emails + phones)

    if not contacts:
        return text

    pattern = '|'.join(
        re.escape(contact)
        for contact in sorted(contacts, key=len, reverse=True)
    )

    matches = list(re.finditer(pattern, text))

    for match in reversed(matches):
        start, end = match.span()
        text = text[:start] + text[end:]

    return text
