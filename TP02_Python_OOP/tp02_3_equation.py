class EquationCalculator:
    """A class for calculating x."""

    def __init__(self, y, z):
        self.y = y
        self.z = z

    def calculate_x(self):
        if self.y == 0 or self.z == 0:
            raise ValueError("y and z must not be zero.")

        if self.y + self.z == 0:
            raise ValueError("y + z must not be zero.")

        x = (self.y * self.z) / (self.y + self.z)

        return x

    def display_result(self):
        x = self.calculate_x()
        print(f"x = {x}")
print(__name__)