''''
Practice 2: Bank Account
Objective: Practice class attributes, instance attributes, and instance methods.
Tasks:
1. Create a class named BankAccount.
2. Define a class attribute bank_name = "ITC Bank".
3. Define a constructor with owner, account_number, and balance.
4. Create a method named deposit(amount).
5. Create a method named withdraw(amount).
6. Create a method named display_balance().
7. Create two bank account objects.
8. Test deposit and withdrawal operations.
Requirements:
• Adeposit amount must be positive.
• Awithdrawal amount must be positive.
• Awithdrawal cannot exceed the account balance
'''


class BankAccount:
    # Class attribute
    bank_name = "ITC Bank"

    # Constructor
    def __init__(self, owner, account_number, balance):
        self.owner = owner
        self.account_number = account_number
        self.balance = balance

    # Deposit method
    def deposit(self, amount):
        if amount <= 0:
            return "Invalid deposit amount"

        self.balance += amount
        return self.balance

    # Withdrawal method
    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdrawal amount"
        elif amount > self.balance:
            return "Insufficient balance"

        self.balance -= amount
        return self.balance

    # Display balance
    def display_balance(self):
        return self.balance


# Create bank account object                 
account1 = BankAccount("Visal", "10001", 1000)
account2 = BankAccount("Dara", "10002", 500)

# Display initial information
print(f"Bank: {BankAccount.bank_name}")
print(f"Account Owner: {account1.owner}")
print(f"Initial Balance: ${account1.balance}")

# Deposit operation
print(f"\nDeposit: $500")
account1.deposit(500)
print(f"New Balance: ${account1.display_balance()}")

# Withdrawal operation
print(f"\nWithdraw: $200")
account1.withdraw(200)
print(f"Final Balance: ${account1.display_balance()}")
