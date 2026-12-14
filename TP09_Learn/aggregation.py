'''
    Aggregation is a relationship in which one object contains or manages references to other independent objects.
    The contained obejcts can exist independently of the container object.
    For example, a Department can contain multiple Teacher objects. A teacher can still exist even if 
the department objects is removed.
'''

class Teacher:

    def __init__(self, name):
        self.name = name 

class Department:

    def __init__(self, name ):
        self.name = name 
        self.teachers = []

    def add_teacher(self, teacher):
            return self.teahcers.append(teacher)

    def show_teacher(self):
            for teacher in self.teachers:
                print(teacher.name)

t1 = Teacher("Visal")
t2 = Teacher("Dara")

department = Department("Applied Mathematics")

department.add_teacher(t1)
department.add_teacher(t1)

department.show_teacher()

'''
Explaination 
- Department manages a collection of Teacher objects
- Teacher are created independently.
- The department stores references to existing teachers
'''