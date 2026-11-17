
# Parent Class
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.__price = price  # Private attribute (Encapsulation)

    # Getter: Get the book price
    def get_price(self):
        return self.__price

    # Setter: Update the book price
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
            print("Price updated successfully!")
        else:
            print("Price must be greater than 0.")

    # Display book information
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: ${self.__price:.2f}")


# Child Class (Inheritance)
class EBook(Book):
    def __init__(self, title, author, price, file_size):
        super().__init__(title, author, price)
        self.file_size = file_size

    # Display EBook information
    def display_info(self):
        super().display_info()
        print(f"File Size: {self.file_size} MB")


# Create a Book object
print("=== Regular Book ===")
book1 = Book("Python Basics", "John Smith", 25.50)
book1.display_info()

# Demonstrate Encapsulation
print("\n=== Encapsulation ===")
print("Current Price:", book1.get_price())

book1.set_price(30.00)
print("New Price:", book1.get_price())

# Create an EBook object
print("\n=== EBook ===")
ebook1 = EBook("Learn Python", "David Lee", 15.00, 5.5)
ebook1.display_info()
