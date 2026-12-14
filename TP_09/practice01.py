
# Class: Book
class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")


# Class: Member
class Member:

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []


# Class: Library
class Library:

    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []

    # Add Book
    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added successfully.")

    # Add Member
    def add_member(self, member):
        self.members.append(member)
        print(f"Member '{member.name}' added successfully.")

    # Borrow Book
    def borrow_book(self, member, book):

        if member not in self.members:
            print("Member not found!")
        elif book not in self.books:
            print("Book not found!")
        elif book.is_borrowed:
            print("Book is already borrowed!")
        else:
            book.is_borrowed = True
            member.borrowed_books.append(book)
            print(f"{member.name} borrowed '{book.title}'.")

    # Return Book
    def return_book(self, member, book):

        if book in member.borrowed_books:
            book.is_borrowed = False
            member.borrowed_books.remove(book)
            print(f"{member.name} returned '{book.title}'.")
        else:
            print("This member did not borrow this book.")

    # Display Available Books
    def display_available_books(self):

        print("\n=== Available Books ===")

        for book in self.books:
            if not book.is_borrowed:
                book.display_info()
                print("-------------------")


# Create Objects
library = Library("ITC Library")

book1 = Book("Python Programming", "John Smith", "ISBN001")
book2 = Book("Data Science", "David Lee", "ISBN002")

member1 = Member("Menghean", "M001")

# Add Books and Members
library.add_book(book1)
library.add_book(book2)
library.add_member(member1)

# Borrow Book
library.borrow_book(member1, book1)

# Display Available Books
library.display_available_books()

# Return Book
library.return_book(member1, book1)

# Display Available Books Again
library.display_available_books()
