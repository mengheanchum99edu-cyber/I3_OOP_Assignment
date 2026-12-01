'''
 Practice 3: Rectangle Calculator
Objective: Practice instance methods and static methods.
Tasks:
1. Create a class named Rectangle.
2. Define a constructor with width and length.
3. Create an instance method area().
4. Create an instance method perimeter()
5. Create a static method is_valid(width, length).
6. The rectangle must have positive dimensions.
7. Create at least three Rectangle objects.
8. Display their areas and perimeters
'''

class Rectangle:
    def __init__(self, width, length):
        Rectangle.is_valid(width, length)
        self.width = width
        self.length = length

    def area(self):
        return self.width * self.length

    def perimeter(self):
        return 2 * (self.width + self.length)

    @staticmethod
    def is_valid(width, length):
        if width <= 0 or length <= 0:
            raise ValueError("Width and Length must be greater than 0")

    def display(self):
        return (
            f"Length    : {self.length}\n"
            f"Width     : {self.width}\n"
            f"Area      : {self.area()}\n"
            f"Perimeter : {self.perimeter()}"
        )


rectangle1 = Rectangle(5, 10)
rectangle2 = Rectangle(4, 11)

for i, rec in enumerate([rectangle1, rectangle2], start=1):
    print(f"\nRectangle {i}")
    print(rec.display())
