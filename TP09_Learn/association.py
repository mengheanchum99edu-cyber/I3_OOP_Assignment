'''
    Association is a relationship in which two independent objects interact with each other.
The objects can exist independently.
    For example, a Teacher and a Student can interact in a university system. A teacher can teach
students, and students can exist independently of a particular teacher.
'''

class Student:

    def __init__(self, name):
        self.name = name 

class Teacher:

    def __init__(self, name):
        self.name = name 

    def teach(self, student):
        return f"{self.name} teaches {student.name}"

student = Student("Dara")
teacher = Teacher("Visal")

print(teacher.teach(student))
'''
- Teacher and Student are independent classes
- The teacher recieves a Student object as argument
- The objects interact through a method call
'''
