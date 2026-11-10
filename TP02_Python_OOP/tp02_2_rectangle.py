class Rectangle:
    """A class for calculating a rectangle."""

    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")

        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def display(self):
        print(f"Area      : {self.area()}")
        print(f"Perimeter : {self.perimeter()}")

print(__name__)