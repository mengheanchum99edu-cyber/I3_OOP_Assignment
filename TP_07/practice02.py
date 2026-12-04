
class Device:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def device_info(self):
        print(f"Brand: {self.brand}")
        print(f"Price: ${self.price}")


# First child class
class Computer(Device):
    def __init__(self, brand, price, processor, ram):
        super().__init__(brand, price)
        self.processor = processor
        self.ram = ram


# Second child class
class Laptop(Computer):
    def __init__(self, brand, price, processor, ram, battery, weight):
        super().__init__(brand, price, processor, ram)
        self.battery = battery
        self.weight = weight

    def device_info(self):
        super().device_info()
        print(f"Processor: {self.processor}")
        print(f"RAM: {self.ram}")
        print(f"Battery: {self.battery}")
        print(f"Weight: {self.weight}")


# Create a Laptop object
laptop1 = Laptop("Dell", 1200, "Intel Core i7", "16GB", "6 hours", "1.8 kg")

# Display information
laptop1.device_info()
