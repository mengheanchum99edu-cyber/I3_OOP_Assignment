''''
Practice 6: Bank Customer Management System
Objective: Combine encapsulation, validation, private attributes, and object methods
in a mini project.
Scenario:
Develop a simple bank customer management system. Each customer has personal
information and a bank account balance.
The system must protect customer information and provide controlled operations.
Tasks:
1. Create a class named BankCustomer.
2. Define private attributes:
• __name
• __customer_id
• __balance
3. Create getter methods for customer information.
4. Create a method deposit(amount).
5. Create a method withdraw(amount).
6. Create a method transfer(other, amount).
7. Validate all financial transactions.
8. Prevent transfers to the same account.
9. Prevent transactions with invalid amounts.
10. Implement __str__().
11. Create at least three customer objects.
12. Test deposits, withdrawals, and transfers
'''


class BankCustomer:
    def __init__(self, name, customer_id, balance):
        self.__name = name
        self.__customer_id = customer_id

        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.__balance = balance

    # Getter methods
    def get_name(self):
        return self.__name

    def get_customer_id(self):
        return self.__customer_id

    def get_balance(self):
        return self.__balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than 0")

        self.__balance += amount

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than 0")

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount

    # Transfer money to another customer
    def transfer(self, other, amount):
        if not isinstance(other, BankCustomer):
            raise TypeError("Transfer destination must be a BankCustomer")

        if self is other:
            raise ValueError("Cannot transfer money to the same account")

        if amount <= 0:
            raise ValueError("Transfer amount must be greater than 0")

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount
        other.__balance += amount

    # Display customer information
    def __str__(self):
        return (
            f"Customer: {self.__name}\n"
            f"Customer ID: {self.__customer_id}\n"
            f"Balance: {self.__balance}"
        )


# Create three customer objects
customer1 = BankCustomer("Visal", "C001", 2000)
customer2 = BankCustomer("Dara", "C002", 1500)
customer3 = BankCustomer("Lina", "C003", 3000)


# Test the banking system
print("========== BANK CUSTOMER SYSTEM ==========\n")

print(f"Customer: {customer1.get_name()}")
print(f"Customer ID: {customer1.get_customer_id()}")
print(f"Initial Balance: {customer1.get_balance()}")

print("\nDeposit: 500")
customer1.deposit(500)
print(f"New Balance: {customer1.get_balance()}")

print("\nTransfer: 300")
customer1.transfer(customer2, 300)
print(f"Remaining Balance: {customer1.get_balance()}")

print("\n========== TRANSACTION COMPLETED ==========")

# Check the receiver's balance
print(f"\n{customer2.get_name()}'s New Balance: {customer2.get_balance()}")



'''
Questions:
1. Why should the balance be private?
2. Why should every transaction be validated?
3. How can one object communicate with another object?
4. Why is encapsulation important in banking systems?
Answer
1. The balance should be private to protect the customer's financial information and prevent direct modification from outside the class.
2Every transaction should be validated to prevent errors and unauthorized or invalid operations.

For example:
- Customers cannot deposit a negative amount.
- Customers cannot withdraw more money than their balance.
- Customers cannot transfer zero or negative amounts.
- Customers cannot transfer money to the same account.
3. One object can communicate with another object by calling its methods or accessing its public attributes.
4.Encapsulation is important because it protects sensitive customer information and controls how data can be accessed or modified.

It helps:
- Protect customers' personal and financial information.
- Prevent unauthorized changes to account balances.
- Ensure transactions follow specific rules.
- Reduce errors and maintain data consistency.
'''
