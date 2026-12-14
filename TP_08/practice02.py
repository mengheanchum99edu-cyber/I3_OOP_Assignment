
from abc import ABC, abstractmethod


# Abstract Parent Class
class BankAccount(ABC):

    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def check_balance(self):
        print("Current Balance:", self.balance)


# Saving Account
class SavingAccount(BankAccount):

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.balance += amount
            print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawal successful!")


# Current Account
class CurrentAccount(BankAccount):

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.balance += amount
            print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawal successful!")


# Create Objects
saving = SavingAccount(1000)
current = CurrentAccount(2000)


# Test Saving Account
print("=== Saving Account ===")
saving.deposit(500)
saving.withdraw(200)
saving.check_balance()

print("\n=== Current Account ===")
current.deposit(1000)
current.withdraw(500)
current.check_balance()
