'''
Exercise 1: Create Classes and Objects (Car)
1. Create a class named Car.
2. Define a constructor with two parameters: make and model.
3. Initialize the attributes using self.
4. Create three different car objects.
5. Display the make and model of each car
'''
class Car():
    def __init__(self, make, model):
        #Initialize attributes
        self.make = make
        self.model = model
    def display_information(self):
        return f"{self.make} - {self.model}"
        
# Create three objects
car1 = Car("Lexus", "RX350")
car2 = Car("Toyota", "Camry")
car3 = Car("Ford", "Mustang")

# Display information
print("Car 1:   ",car1.display_information())
print("Car 2:   ",car2.display_information())
print("Car 3:   ",car3.display_information())

'''
        ***Questions***
1. What is a class?
2. What is an object?
3. What is the purpose of __init__()?
4. Why do we use self?
        ***Answers***
1. Class is a blueprint or template used to create objects.
2. Object is an instance of the class
3. __init__ is a special method(constructor) that automatically runs when we create a new object.
4. 'self' refer to the current object. We use it to access and store attribute and call method belonging to that particular object.
'''