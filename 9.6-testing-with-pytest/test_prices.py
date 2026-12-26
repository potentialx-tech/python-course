import pytest

from prices import final_price


def test_no_discount():
    assert final_price(200, 0) == 200


def test_ten_percent():
    assert final_price(200, 10) == 180


def test_rounds_to_cents():
    assert final_price(19.99, 15) == 16.99


def test_invalid_discount():
    with pytest.raises(ValueError):
        final_price(100, 120)
