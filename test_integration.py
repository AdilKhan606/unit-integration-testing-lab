import pytest
from bank_app import transfer, calculate_interest


def test_transfer_success():
    b1, b2 = transfer(2000, 1000, 500)
    assert b1 == 1500
    assert b2 == 1500


def test_transfer_insufficient_balance():
    with pytest.raises(ValueError):
        transfer(300, 1000, 500)


def test_transfer_then_interest():
    b1, b2 = transfer(5000, 2000, 1000)
    new_balance = calculate_interest(b2, 10, 1)
    assert new_balance == 3300
