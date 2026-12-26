import re

# Find every phone number in a text
text = "Call 555-123-4567 or 555.987.6543 before Friday."
phones = re.findall(r"\d{3}[-.]\d{3}[-.]\d{4}", text)
print(phones)

# Validate emails: the whole text has to match the pattern
pattern = r"[\w.-]+@[\w-]+\.[a-z]{2,}"
emails = [
    "amy@example.com",
    "zoë.adams@company.io",
    "ben@@example.com",
    "write to amy@example.com",
]
for email in emails:
    if re.fullmatch(pattern, email):
        print("Valid:", email)
    else:
        print("Invalid:", email)

# Pull out the parts of a date with groups
date = re.search(r"(\d{2})/(\d{2})/(\d{4})", "Due: 03/15/2026")
month, day, year = date.groups()
print(month, day, year)
