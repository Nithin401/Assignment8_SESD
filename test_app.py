import pytest
from app import Account, SavingsAccount, CurrentAccount, Transaction

@pytest.fixture
def accounts():
    acc1 = SavingsAccount("101", "Alice", 1000)
    acc2 = CurrentAccount("102", "Bob", 500)
    return acc1, acc2


def test_deposit(accounts):
    acc1, _ = accounts
    acc1.deposit(500)
    assert acc1.balance == 1500


def test_withdraw_success(accounts):
    acc1, _ = accounts
    acc1.withdraw(200)
    assert acc1.balance == 800


def test_withdraw_insufficient_balance(accounts):
    acc1, _ = accounts
    with pytest.raises(ValueError, match="Insufficient balance"):
        acc1.withdraw(2000)


def test_transfer(accounts):
    acc1, acc2 = accounts
    acc1.transfer(300, acc2)
    assert acc1.balance == 700
    assert acc2.balance == 800


def test_interest_calculation(accounts):
    acc1, _ = accounts
    interest = acc1.calculate_interest()
    assert interest == pytest.approx(1000 * 0.05)
    assert acc1.balance == pytest.approx(1050)


def test_interest_not_in_current_account(accounts):
    _, acc2 = accounts
    with pytest.raises(AttributeError):
        acc2.calculate_interest()


def test_transaction_class(accounts):
    acc1, acc2 = accounts
    t = Transaction(acc1, acc2, 200)
    msg = t.execute()
    assert "Transferred 200" in msg
    assert acc1.balance == 800
    assert acc2.balance == 700
