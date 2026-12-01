''''
 Practice 5: Temperature Converter
Objective: Practice static methods and mathematical operations in OOP.
Tasks:
1. Create a class named Temperature.
2. Create a static method celsius_to_fahrenheit(celsius).
3. Create a static method fahrenheit_to_celsius(fahrenheit).
4. Create a static method celsius_to_kelvin(celsius).
5. Test the methods with different temperatures.
6. Display all conversion results
'''
class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return 9 / 5 * celsius +32
    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        return (9 / 5)* ( fahrenheit - 32)
    @staticmethod
    def celsius_to_kelvin(celsius):
        return celsius + 273.15

print("Celsius : ", Temperature.fahrenheit_to_celsius(35))
print("Fahrenheit : ", Temperature.celsius_to_fahrenheit(45))
print("Kelvin : ", Temperature.celsius_to_kelvin(65))
    