'''
 Exercise 3: Instance Methods and Class Methods (Dog)
Objective:
    Understand how to define and call instance methods and class methods.
Tasks:
1. Create a class named Dog.
2. Define aclass attribute species.
3. Define a constructor with name and color.
4. Create an instance method named bark().
5. Create a classmethod named get_species().
6. Create two Dog objects.
7. Call methods using both objects and the class
'''
class Dog:
    species = "Canine"
    def __init__(self, name, color):
        self.name = name 
        self.color = color
    # create an instance method
    def bark(self):
        return f"{self.name} barks : Woof! Woof!"
    @classmethod
    def get_species(cls):
        return f"{cls.species}"
dog1 = Dog("Jerry", "Black")
dog2 = Dog("JoJo", "White")

# Call methods

print("Dog Name  : ", dog1.name)
print("Dog Color : ", dog1.color)
print(dog1.bark())
print("\n")
print("Dog Species : ", dog1.species)
print("Dog Species : ", dog2.species)

'''
            ***Questions***
1. What is self ?
2. What is cls ?
3. What is the difference between instance methods and class methods?
4. Can a class method access a class attribute?
            ***Answers***
1. self refers to the current object (instance) of a class. It allows us to access the object's attributes and methods.
2. cls refer to the current class itself. It is used in class methods to access class attributes and other class methods.
3. - Instance methods use self and work with individual objects. They can access instance attributes and class attributes.
   - Class methods use cls and work with the class itself. They can access class attributes and other class method. Class method use decorator @classmethod
   Note: No, a class method cannot directly access an instance attribute because it uses cls, which refers to the class, not an individual object.
4. Yes. A class method can access class attributes using cls.
'''