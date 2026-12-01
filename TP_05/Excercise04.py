''''
Exercise 4: Class Method and Static Method (Point2D)

Objective:
Implement instance methods, class methods, and static methods in a single class.

Tasks:
1. Create a class named Point2D.
2. Define a class attribute named info.
3. Define a constructor with parameters x and y.
4. Create an instance method named magnitude().
5. Calculate the Euclidean distance from the origin using:
   d = √(x² + y²)
6. Create a class method named get_info().
7. Create a static method named point2d_def().
8. Create two Point2D objects.
9. Display their coordinates and magnitudes.
'''


import math

class Point2D:
    # Class attribute
    info = "This is a 2D point"

    # Constructor
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Instance method
    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2)

    # Class method
    @classmethod
    def get_info(cls):
        return cls.info

    # Static method
    @staticmethod
    def point2d_def():
        return "Two dimensional point of the form (x, y)"


# Create two objects
point1 = Point2D(2, 4)
point2 = Point2D(3, 4)

# Display class information
print(Point2D.get_info())
print(Point2D.point2d_def())

# Display Point 1
print(f"\nPoint 1: ({point1.x}, {point1.y})")
print(f"Magnitude: {point1.magnitude():.4f}")

# Display Point 2
print(f"\nPoint 2: ({point2.x}, {point2.y})")
print(f"Magnitude: {point2.magnitude():.1f}")
'''
            ***Questions***
1. What is an instance method?
2. What is a class method?
3. What is a static method?
4. Why does a static method not require self or cls?
5. What is the difference between @classmethod and @staticmethod?
            ***Answers***
1. An instance method is a method that works with an object (instance) of a class.It uses self as its first parameter. It can access and modify instance attributes.
2. A class method is a method that works with the class itself rather than a specific object object. It uses @classmethod as a decorater and cls as its first parameter. It can access and modify class attributes.
3. A static method is a method that belongs to a class but does not depend on an object or the class itself. It uses @staticmethod as a decorater. It does not require self or cls. It usually performs a general task related to the class.
4. Because static method does not need to access :
   - self : instance attributes or instance method
   - cls : class attribute or class methods.

5.  Feather                     @classmethod                @staticmethod
    Firs parameter              cls                         none
    Access class attribute      Yes                         Not directly
    Access instance attribute   No, not directly            No, not directly
    Need an object              No                          No
    Automatically recieves      Class                       Nothing
    Main purpose                work with class data        Perform independent tasks

'''