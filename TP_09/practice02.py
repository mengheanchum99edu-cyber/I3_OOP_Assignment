
# Class: Product
class Product:

    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id


# Class: Customer
class Customer:

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.cart = ShoppingCart()


# Class: ShoppingCart
class ShoppingCart:

    def __init__(self):
        self.products = []

    # Add Product
    def add_product(self, product):
        self.products.append(product)
        print(f"{product.name} added to cart.")

    # Remove Product
    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
            print(f"{product.name} removed from cart.")
        else:
            print("Product not found!")

    # Calculate Total
    def calculate_total(self):
        return sum(product.price for product in self.products)

    # Display Cart
    def display_cart(self):

        print("\n=== Shopping Cart ===")

        for product in self.products:
            print(f"{product.name}: ${product.price:.2f}")

        print(f"Total: ${self.calculate_total():.2f}")


# Class: Order
class Order:

    def __init__(self, customer, cart):
        self.customer = customer
        self.products = cart.products.copy()
        self.total = cart.calculate_total()

    def display_order(self):

        print("\n=== Order Details ===")
        print("Customer:", self.customer.name)
        print("Email:", self.customer.email)

        for product in self.products:
            print(f"{product.name}: ${product.price:.2f}")

        print(f"Total Price: ${self.total:.2f}")


# Create Objects
customer1 = Customer("Menghean", "menghean@gmail.com")

product1 = Product("Laptop", 800, "P001")
product2 = Product("Mouse", 20, "P002")
product3 = Product("Keyboard", 35, "P003")

# Add Products
customer1.cart.add_product(product1)
customer1.cart.add_product(product2)
customer1.cart.add_product(product3)

# Display Cart
customer1.cart.display_cart()

# Remove Product
customer1.cart.remove_product(product2)

# Create Order
order1 = Order(customer1, customer1.cart)

# Display Order
order1.display_order()
