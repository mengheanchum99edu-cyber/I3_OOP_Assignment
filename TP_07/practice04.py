'''
Practice 4: Banking System
Objective: Practice single inheritance and method overriding.
Tasks:
1. Create a parent class named Account.
2. Define attributes owner and balance.
3. Create methods deposit() and withdraw().
4. Create a child class named SavingsAccount.
5. Add an attribute interest_rate.
6. Create a method calculate_interest().
7. Create another child class named CurrentAccount.
8. Add an attribute overdraft_limit.
9. Override the withdrawal method to apply the overdraft rule.
10. Test both account types.
'''


class Account:
    def __init__(self, owner, balance):
        Account.is_valid_balance(balance)
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("Invalid withdrawal amount")
        self.balance -= amount

    def display_info(self):
        return (
            f"Owner     : {self.owner}\n"
            f"Balance   : {self.balance}\n"
        )

    @staticmethod
    def is_valid_balance(balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative")


class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        return self.balance * self.interest_rate / 100

    def display_info(self):
        return (
            "Savings Account\n"
            + super().display_info()
            + f"Interest Rate: {self.interest_rate}%\n"
            + f"Interest: {self.calculate_interest()}"
        )


class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    # Method overriding
    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance + self.overdraft_limit:
            raise ValueError("Invalid withdrawal amount or overdraft limit exceeded")

        self.balance -= amount

    def display_info(self):
        return (
            "Current Account\n"
            + super().display_info()
            + f"Overdraft Limit: {self.overdraft_limit}"
        )


# Testing
savings = SavingsAccount("Visal", 2000, 5)

current = CurrentAccount("Dara", 2000, 500)

print(savings.display_info())

print()

print(current.display_info())
