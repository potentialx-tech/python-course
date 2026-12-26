# Store every phone number in the same format: "(555) 123-4567"


def normalize_phone(text: str) -> str:
    """Return the number as "(555) 123-4567" or raise ValueError."""
    allowed = " -.()+"
    for char in text:
        if not char.isdigit() and char not in allowed:
            raise ValueError(f"Invalid character in phone number: {char!r}")

    digits = "".join(c for c in text if c.isdigit())
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) != 10:
        raise ValueError(f"A phone number needs 10 digits: {text!r}")

    return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
