
# Class: Student
class Student:

    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name


# Class: Teacher
class Teacher:

    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name


# Class: Course
class Course:

    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.teacher = None
        self.students = []

    # Assign Teacher
    def assign_teacher(self, teacher):
        self.teacher = teacher
        print(f"{teacher.name} assigned to {self.course_name}.")

    # Enroll Student
    def enroll_student(self, student):

        if student not in self.students:
            self.students.append(student)
            print(f"{student.name} enrolled successfully.")
        else:
            print("Student already enrolled!")

    # Display Course Information
    def show_course_information(self):

        print("\n=== Course Information ===")
        print("Course:", self.course_name)
        print("Course Code:", self.course_code)

        if self.teacher:
            print("Teacher:", self.teacher.name)
        else:
            print("Teacher: Not assigned")

        print("Students:")

        for student in self.students:
            print(f"- {student.name} ({student.student_id})")


# Class: University
class University:

    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)
        print(f"Course '{course.course_name}' added.")

    def display_courses(self):

        print("\n=== University Courses ===")

        for course in self.courses:
            print(course.course_name)


# Create Objects
university = University("ITC")

teacher1 = Teacher("T001", "Mr. David")

student1 = Student("S001", "Menghean")
student2 = Student("S002", "John")
student3 = Student("S003", "Dara")

course1 = Course("Python Programming", "CS101")

# Assign Teacher
course1.assign_teacher(teacher1)

# Enroll Students
course1.enroll_student(student1)
course1.enroll_student(student2)
course1.enroll_student(student3)

# Add Course to University
university.add_course(course1)

# Display Information
university.display_courses()
course1.show_course_information()
