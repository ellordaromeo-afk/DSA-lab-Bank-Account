"""bank_account.py"""

class BankAccount:
    """An account that will not let itself go negative."""

    def __init__(self, owner, balance=0):
        # Step 1
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self._owner = owner
        self._balance = balance

    def get_balance(self):
        # Step 2
        return self._balance

    def deposit(self, amount):
        # Step 3
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        # Step 4
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount

    def __str__(self):
        # Step 5
        return f"{self._owner}: {self._balance:.2f}"


if __name__ == "__main__":
    print("BankAccount starter. Run: python test_bank_account.py")