class Account:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        return self.balance

    def transfer(self, amount, target_account):
        if amount <= 0:
            raise ValueError("Transfer amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance for transfer")
        self.balance -= amount
        target_account.balance += amount
        return True


class SavingsAccount(Account):
    def __init__(self, account_number, name, balance=0, interest_rate=0.05):
        super().__init__(account_number, name, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return interest


class CurrentAccount(Account):
    def __init__(self, account_number, name, balance=0):
        super().__init__(account_number, name, balance)
        # Current accounts usually do not have interest


class Transaction:
    def __init__(self, from_acc, to_acc, amount):
        self.from_acc = from_acc
        self.to_acc = to_acc
        self.amount = amount

    def execute(self):
        self.from_acc.transfer(self.amount, self.to_acc)
        return f"Transferred {self.amount} from {self.from_acc.name} to {self.to_acc.name}"
