'''
Practice 4: Mobile Phone Management
Objective: Practice encapsulation and validation of multiple attributes.
Tasks:
1. Create a class named MobilePhone.
2. Define private attributes: __brand, __model, and __battery.
3. Create getter methods for each attribute.
4. Create a method charge(amount).
5. Create a method use_battery(amount).
6. Ensure battery remains between 0 and 100.
7. Prevent charging beyond 100 percent.
8. Implement __str__()
'''


class MobilePhone:
    def __init__(self, brand, model, battery):
        self.__brand = brand
        self.__model = model

        if battery < 0 or battery > 100:
            raise ValueError("Battery must be between 0 and 100")

        self.__battery = battery

    # Getter methods
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    # Charge battery
    def charge(self, amount):
        if amount <= 0:
            raise ValueError("Charging amount must be positive")

        if self.__battery + amount > 100:
            raise ValueError("Battery cannot exceed 100%")

        self.__battery += amount

    # Use battery
    def use_battery(self, amount):
        if amount <= 0:
            raise ValueError("Usage amount must be positive")

        if amount > self.__battery:
            raise ValueError("Not enough battery")

        self.__battery -= amount

    # String representation
    def __str__(self):
        return (
            f"Brand: {self.__brand}\n"
            f"Model: {self.__model}\n"
            f"Battery: {self.__battery}%"
        )


# Create an object
phone = MobilePhone("Samsung", "Galaxy S24", 80)

# Display phone information
print(phone)

# Charge the phone
print("\nCharging: 10%")
phone.charge(10)

print(f"New Battery: {phone.get_battery()}%")

    
         
