
class Student:

    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades

    def __str__(self):
        return (f"Name: {self.name}\n"
                f"Student ID: {self.student_id}\n"
                f"Grades: {self.grades}")


    def __len__(self):
        return len(self.grades)

    # Object representation
    def __repr__(self):
        return (f"Student('{self.name}', "
                f"'{self.student_id}', {self.grades})")

    # Calculate average
    def average_grade(self):
        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)


# Create Object
student = Student("Menghean","ITC001",[85, 90, 78, 92, 88])


# Display Information
print("=== Student Information ===")
print(student)

print("\nNumber of Grades:", len(student))

print("Average Grade:", student.average_grade())

print("\nObject Representation:")
print(repr(student))
