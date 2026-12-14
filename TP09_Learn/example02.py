# University Management System

class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self. name = name 

class Course:
    def __init__(self, course_name ):
        self.course_name = course_name
        self.students = []

    def enroll(self, student):
        self.students.append(student)

    def show_students(self):
        print("Course : ", self.course_name)

        for student in self.students:
            print(student.student_id, student.name)

s1 = Student("S001", "Dara")
s2 = Student("S002", "Sokha")

course = Course("Object- Oreinted Programming")

course.enroll(s1)
course.enroll(s2)

course.show_students()
'''
Explaination 
A course object manages multiple Student objects. Student are created independently and cam enroll in different courses
'''