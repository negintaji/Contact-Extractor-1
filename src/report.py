
def display_report(emails, phones):

    print("\n" + "=" * 40)
    print("          CONTACT REPORT")
    print("=" * 40)

    print(f"\nTotal emails found: {len(emails)}")

    if emails:
        for index, email in enumerate(emails, start=1):
            print(f"  {index}. {email}")
    else:
        print("  No emails found.")

    print(f"\nTotal phone numbers found: {len(phones)}")

    if phones:
        for index, phone in enumerate(phones, start=1):
            print(f"  {index}. {phone}")
    else:
        print("  No phone numbers found.")

    print("\n" + "=" * 40)
