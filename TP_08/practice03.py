
# Parent Class
class Animal:

    def sound(self):
        print("Animal makes a sound.")


# Child Classes
class Dog(Animal):

    def sound(self):
        print("Dog: Woof Woof!")


class Cat(Animal):

    def sound(self):
        print("Cat: Meow Meow!")


class Cow(Animal):

    def sound(self):
        print("Cow: Moo Moo!")


class Duck(Animal):

    def sound(self):
        print("Duck: Quack Quack!")


class Lion(Animal):

    def sound(self):
        print("Lion: Roar Roar!")


# Polymorphic Function
def make_sound(animal):
    animal.sound()


# Create Objects
animals = [Dog(), Cat(), Cow(), Duck(), Lion() ]


# Call the Same Function for Different Objects
for animal in animals:
    make_sound(animal)
