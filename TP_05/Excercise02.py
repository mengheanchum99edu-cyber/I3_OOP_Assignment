'''
Exercise 2: Instance and Class Attributes (Dog)
Objective:
    Understand the differences between instance attributes and class attributes.
Tasks:
1. Create a class named Dog.
2. Define a class attribute species with the value "Canine".
3. Define a constructor with two parameters: name and kind.
4. Initialize both instance attributes.
5. Create three Dog objects with different names and breeds.
6. Display the species, name, and kind of each dog.
7. Modify the name of one dog and display the updated information
'''
class Dog:
    species = "Canine"

    def __init__(self, name, kind):
        self.name = name
        self.kind = kind
    def display_info(self):
        return f"{self.name} - {self.kind}"
# create and object of Dog
dog1 = Dog("Jerry", "Golden Retriever")
dog2 = Dog("JoJo", "Pomeranian")
dog3 = Dog("Max", "German Shepherd")
# Display all information of Dog
print("Dog  1:  ", dog1.display_info())
print("Dog  2:  ", dog2.display_info())
print("Dog  3:  ", dog3.display_info())

'''
         ***Question***
1. What is an instance attribute?
2. What is a class attribute?
3. Can all objects access the class attribute?
4. If we modify dog1.name, will dog2.name change? Explain
         ***Answers***
1. Instance attributes belong to individual objects. Each object has its own value.
2. A class attribute is a variable that belongs to the class and is shared by all objects created from that class by default.
3. Yes. All objects created from the same class can access its class attributes, unless they are overridden by instance attributes.
4. No. Because name is an instance attribute. Each object has its own seperate value. Changing dog1.name does not affect dog2.name

'''