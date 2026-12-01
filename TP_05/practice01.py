'''
 Practice 1: Student Information System
Objective: Practice classes, objects, constructors, and instance methods.
Tasks:
1. Create a class named Student.
2. Define a constructor with name, age, and student_id.
3. Create an instance method named details().
4. Create an instance method named is_adult().
5. Create three student objects.
6. Display the information of each student
'''

class Student:
    # Define constructor
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id

    # Instance method
    def details(self):
        return (
            f"Student Name : {self.name}\n"
            f"Age : {self.age}\n"
            f"Student ID : {self.student_id}\n"
            f"Adult : {self.is_adult()}\n"
        )

    # Instance method
    def is_adult(self):
        if self.age <= 0:
            return "Invalid Age"
        elif self.age >= 18:
            return "Yes"
        else:
            return "No"


# Create three Student objects
student1 = Student("Visal", 22, "e20241134")
student2 = Student("Dara", 24, "20244567")
student3 = Student("Dalin", 32, "e20241255")

# Display student information
for i, s in enumerate([student1, student2, student3], start=1):
    print(f"\n========== Student {i} ==========")
    print(s.details())
'''
Questions:
1. Why do we use a constructor?
2. What is the role of instance methods?
Answer
1. We use a constructor to initialize an object's attributes and assign initial values when an object is created.
2. Instance methods are used to access, modify, and perform operations on an object's attributes. They use self to refer to the current object.
'''