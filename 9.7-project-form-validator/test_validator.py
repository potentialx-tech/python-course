import pytest

from validator import is_valid, strong_password, validate_form

GOOD_EMAILS = ["amy@example.com", "ben.lee@company.co.uk"]
BAD_EMAILS = ["amy@", "amy@example", "amy example.com"]
GOOD_PHONES = ["5551234567", "555 123 4567", "555-123-4567"]


@pytest.mark.parametrize("email", GOOD_EMAILS)
def test_good_email(email):
    assert is_valid("email", email)


@pytest.mark.parametrize("email", BAD_EMAILS)
def test_bad_email(email):
    assert not is_valid("email", email)


@pytest.mark.parametrize("phone", GOOD_PHONES)
def test_good_phone(phone):
    assert is_valid("phone", phone)


def test_password():
    assert strong_password("Python123")
    assert not strong_password("python123")
    assert not strong_password("Py1")


def test_whole_form():
    form = {"email": "amy@", "zip_code": "90210"}
    errors = validate_form(form)
    assert errors == ["email: 'amy@' is not valid"]
