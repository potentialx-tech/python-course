import re

PATTERNS = {
    "email": r"[\w.-]+@[\w.-]+\.[a-z]{2,}",
    "phone": r"\d{10}",
    "zip_code": r"\d{5}",
}


def is_valid(field, value):
    if field == "phone":
        value = re.sub(r"[ -]", "", value)
    return re.fullmatch(PATTERNS[field], value) is not None


def strong_password(password):
    if len(password) < 8:
        return False
    has_number = re.search(r"\d", password) is not None
    has_uppercase = re.search(r"[A-Z]", password) is not None
    return has_number and has_uppercase


def validate_form(form):
    errors = []
    for field, value in form.items():
        if field == "password":
            ok = strong_password(value)
        else:
            ok = is_valid(field, value)
        if not ok:
            errors.append(f"{field}: '{value}' is not valid")
    return errors


if __name__ == "__main__":
    form = {
        "email": "amy@example",
        "phone": "555 123 4567",
        "zip_code": "9021",
        "password": "python123",
    }
    for error in validate_form(form):
        print(error)
