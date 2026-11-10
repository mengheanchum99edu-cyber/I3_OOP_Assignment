class LuckyNumberGame:
    """A class that adds one to a number."""

    def __init__(self, number):
        self.number = number

    def get_next_number(self):
        return self.number + 1

    def get_result(self):
        return self.get_next_number()
