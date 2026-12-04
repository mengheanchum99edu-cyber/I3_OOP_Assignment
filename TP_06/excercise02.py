'''
Practice 2: Product Inventory System
Objective: Apply encapsulation to manage product information and inventory quanti
ties.
Tasks:
1. Create a class named Product.
2. Define private attributes: __name, __price, and __quantity.
3. Create getter methods.
4. Create a method add_stock(quantity).
5. Create a method remove_stock(quantity).
6. Prevent negative stock quantities.
7. Prevent removing more products than available.
8. Create a method total_value().
9. Create at least three products.

'''
class Product:
    def __init__(self, name, price, quantity):
        self.__name = name 
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name
    def get_price(self):
        return self.__price
    def get_quantity(self):
        return self.__quantity

    def add_stock(self, quantity):
        if quantity <= 0 :
            raise ValueError("Quantity that you want to add should be greater than 0")

        self.__quantity += quantity
    def remove_stock(self, quantity):
        if quantity <= 0 or quantity > self.__quantity:
            raise ValueError("Quantity you want to remove is negative or bigger than what you have")
        self.__quantity -= quantity
    def total_value(self):
        return self.__quantity * self.__price

    def __str__(self):
        return (
            f"Product     : {self.__name}\n"
            f"Price       : {self.__price}\n"
            f"Quantity    : {self.__quantity}\n"
            f"Total Inventory : {self.total_value()}"
        )

print()
product1 = Product("Laptop", 800, 5)
print(product1)

print()
product1.add_stock(5)
print(product1)

print()
product1.add_stock(100)
print(product1)

print()
product1.remove_stock(100)
print(product1)
