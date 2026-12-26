import pytest

from phones import normalize_phone


@pytest.mark.parametrize(
    "text",
    ["555-123-4567", "555.123.4567", "+1 (555) 123-4567", "5551234567"],
)
def test_valid_formats(text):
    assert normalize_phone(text) == "(555) 123-4567"


def test_too_short():
    with pytest.raises(ValueError):
        normalize_phone("1234")


# The tests you add yourself, after reading the code
def test_empty():
    with pytest.raises(ValueError):
        normalize_phone("")


def test_with_letters():
    with pytest.raises(ValueError):
        normalize_phone("555-123-4567x")


def test_twelve_digits():
    with pytest.raises(ValueError):
        normalize_phone("555 123 456789")
