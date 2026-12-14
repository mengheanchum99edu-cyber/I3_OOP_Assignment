# Method overiding occurs when a child class provide its own implementation of a method inherited from parent

class Vehicle:

    def start(self):
        return "Vehicle is starting"

class Car(Vehicle):
    def start(self):
        return "Car engine is starting"
class Motorcycle(Vehicle):

    def start(self):
        return "Motorcycle engine is starting"

car = Car()
motorcycle = Motorcycle()

print(car.start())
print(motorcycle.start())
    