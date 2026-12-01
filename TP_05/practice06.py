'''
 Practice 6: Product Management System
Objective: Combine classes, objects, constructors, class attributes, instance methods,
class methods, and static methods.
Scenario:
Develop a simple Product Management System for an online store.
Tasks:
1. Create a class named Product.
2. Define a class attribute store_name = "ITC Online Store".
3. Define a class attribute product_count = 0.
4. Define a constructor with:
• name
• price
• quantity
5. Increase the product count when a new object is created.
6. Create an instance method display_product().
7. Create an instance method total_value() to calculate price multiplied by quantity.
8. Create a class method get_product_count().
9. Create a static method is_valid_price(price) to check whether the price is pos
itive.
10. Create at least three Product objects.
11. Display all product information and the total inventory value
'''
class Product:
    store_name = "ITC Online Store"
    product_count = 0

    def __init__(self, name, price, quantity):
        Product.is_valid_price(price)
        self.name = name 
        self.price = price
        self.quantity = quantity
        Product.product_count +=1

    def display_product(self):
        return (
            f"Name     : {self.name}\n"
            f"Price    : ${self.price}\n"
            f"Quantity : {self.quantity}\n"
            f"Total Value : ${self.total_value()}"
        )
    def total_value(self):
        return self.quantity * self.price
    @classmethod
    def get_product_count(cls):
        return cls.product_count
    @staticmethod
    def is_valid_price(price):
        if price < 0:
            raise ValueError("Price cannot be negative")

    

product1 = Product("Laptop", 5, 800)
product2 = Product("Mouse", 20, 15)
product3 = Product("Krud", 10, 30)


print(f"=============={Product.store_name}===============")

inventory_value = 0

for i, product in enumerate([product1, product2, product3], start =1 ):
    print("Product ",i)
    print(product.display_product())

    # find the in ventory value
    inventory_value += product.total_value()

print("Total Product : ", Product.get_product_count())
print("Total Inventory : ", "$",inventory_value)