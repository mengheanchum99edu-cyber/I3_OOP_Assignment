''''
Exercise 5: Mini Project - Library Management System
Objective:
    Apply classes, objects, constructors, instance attributes, class attributes, instance
methods, and class methods to a practical application.
Scenario:
Develop a simple Library Management System using Python OOP.
The system should store information about books and provide methods to display
book details.
Tasks:
1. Create a class named Library.
2. Define a class attribute named library_name with the value "ITC Library".
3. Define a constructor with three parameters:
• book: Book title.
• author: Author’s name.
• book_id: Book identification number.
4. Create an instance method named book_name().
5. Create an instance method named book_author().
6. Create an instance method named book_number().
7. Create a class method named get_library_info().
8. Create at least three Library objects
9.Displayall informationforeachbook
'''
class Libray:
    library_name = "ITC Library"

    # Instanciate constuctor
    def __init__(self, book, author, book_id):
        self.book = book
        self.author = author
        self.book_id = book_id
    def book_name(self):
        return self.book
    def book_author(self):
        return self.author
    def book_number(self):
        return self.book_id

    # Create a class method
    @classmethod
    def get_library_info(cls):
        return cls.library_name

    def display_book_info(self):
        return f"Title\t: {self.book}\nAuthor\t:{self.author}\nBook ID\t:{self.book_id}"

book1 = Libray(
    "Pyhton Programming",
    "Say 01",
    "220918"
)
book2 = Libray(
    "Data Science",
    "John Smith",
    "220918"
)
book3 = Libray(
    "Machine Learning",
    "Tom Mitchell",
    "220920"
) 
# Display all book information
print(f"================== {Libray.get_library_info()} ==============")
i = 0
for b in [book1, book2, book3]:
    i += 1
    print(f"\nBook {i}")
    print(b.display_book_info())
