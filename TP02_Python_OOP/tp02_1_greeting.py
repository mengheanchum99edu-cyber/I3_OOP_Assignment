class Greeting:
    """A class for greeting a user."""

    def __init__(self, name):
        self.name = name

    def say_hello(self):
        """Print a greeting message."""
        print(f"Hello, {self.name}!")

print(__name__)