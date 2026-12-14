
class Vector2D:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Display Vector
    def __str__(self):
        return f"({self.x}, {self.y})"

    # Vector Addition
    def __add__(self, other):
        return Vector2D(
            self.x + other.x,
            self.y + other.y
        )

    # Vector Subtraction
    def __sub__(self, other):
        return Vector2D(
            self.x - other.x,
            self.y - other.y
        )

    # Scalar Multiplication
    def __mul__(self, scalar):
        return Vector2D(
            self.x * scalar,
            self.y * scalar
        )


# Create Objects
v1 = Vector2D(2, 3)
v2 = Vector2D(4, 5)


# Perform Operations
print("Vector 1:", v1)
print("Vector 2:", v2)

print("Addition:", v1 + v2)
print("Subtraction:", v1 - v2)
print("Multiplication:", v1 * 2)
