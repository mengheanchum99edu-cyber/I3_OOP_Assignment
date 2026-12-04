'''
Practice 3: Rectangle Dimension Management
Objective: Practice private dimensions and validation before modifying attributes.
Tasks:
1. Create a class named Rectangle.
2. Define private attributes __length and __width.
3. Create getter methods for both dimensions.
4. Create setter methods for both dimensions.
5. Ensure length and width are positive.
6. Create an instance method area().
7. Create an instance method perimeter().
8. Implement __str__().
'''

class Rectangle:
    def __init__(self, length, width):
        self.__length = 0
        self.__width = 0
        self.set_length(length)
        self.set_width(width)
    def get_length(self):
        return self.__length
    def get_width(self):
        return self.__width
    def set_length(self, length):
        if length <= 0:
            raise ValueError("Length should be greater than 0")
        self.__length = length
    def set_width(self, width):
        if width <= 0:
            raise ValueError(" Width should be greater thann 0")
        self.__width = width
    def area(self):
        return self.__length * self.__width
    def parimeter(self):
        return 2 * (self.__length + self.__width)
    def __str__(self):
        return(
            f"Length       : {self.__length}\n"
            f"Width        : {self.__width}\n"
            f"Area         : {self.area()}\n"
            f"Perimeter    : {self.parimeter()}"
        )

rectangle1 = Rectangle(10, 5)

print(rectangle1)