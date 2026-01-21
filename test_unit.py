import pytest
from bank_app import deposit, withdraw, calculate_interest, check_loan_eligibility


def test_deposit_valid():
    assert deposit(1000, 500) == 1500


def test_deposit_invalid():
    with pytest.raises(ValueError):
        deposit(1000, -100)


def test_withdraw_valid():
    assert withdraw(1000, 300) == 700


def test_withdraw_insufficient():
    with pytest.raises(ValueError):
        withdraw(500, 1000)


def test_calculate_interest_valid():
    assert calculate_interest(1000, 10, 1) == 1100


def test_calculate_interest_negative_balance():
    with pytest.raises(ValueError):
        calculate_interest(-100, 10, 1)


def test_loan_eligibility_true():
    assert check_loan_eligibility(6000, 750) is True


def test_loan_eligibility_false():
    assert check_loan_eligibility(3000, 600) is False
