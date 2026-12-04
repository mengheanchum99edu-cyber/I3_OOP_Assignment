'''
Practice 5: Shape Calculation System
Objective: Practice inheritance and method overriding with mathematical calculations.
Tasks:
1. Create a parent class named Shape.
2. Define a method area().
3. Create a child class named Rectangle.
4. Define attributes length and width.
5. Override the area() method.
6. Create another child class named Circle
7. Define an attribute radius.
8. Override the area() method.
9. Create another child class named Triangle.
10. Define attributes base and height.
11. Override the area() method.
12. Calculate and display all areas
'''
import math

# Parent Class
class Shape:
    def area():
        pass

# Child Class 1
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length  = length
        self.width = width

    def area(self):
        return self.length * self.width

# Child Class 2
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

# Child Class 3
class Triangle(Shape):
    def __init__(self,base, height):
        self.height = height
        self.base = base 

    def area(self):
        return 0.5 * self.base * self.height


rectangle = Rectangle(10, 5)
circle = Circle(5)
triangle = Triangle(8, 6)


print(f"Rectangle Area: {rectangle.area()}")
print(f"Circle Area: {circle.area():.2f}")
print(f"Triangle Area: {triangle.area()}")
