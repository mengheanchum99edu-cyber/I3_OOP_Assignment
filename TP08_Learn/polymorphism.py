# Polymorphism mean that different objects can use the same method name but provide different implementation.
# It allows us to write flexible and reusable functions


class Animal:

    def sound(self):
        return "Animal sound"
class Dog(Animal):

    def sound(self):
        return "Woof Woof"
class Cat(Animal):
    def sound(self):
        return "Meow Meow"

def make_sound(animal):
    return animal.sound()

animals = [Dog(), Cat(), Animal()]

for animal in animals:
    print(make_sound(animal))