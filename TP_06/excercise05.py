''''
 Practice 5: Course Registration System
Objective: Practice private lists, data validation, and methods for managing collections.
Tasks:
1. Create a class named Course.
2. Define private attributes: __course_name, __course_code, and __students.
3. Initialize the students list as an empty list.
4. Create a method add_student(name).
5. Create a method remove_student(name).
6. Prevent duplicate student registrations.
7. Create a method display_students().
8. Create a method student_count().
9. Test the system with at least five students.
'''

class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []

    # Add a student
    def add_student(self, name):
        if not name.strip():
            raise ValueError("Student name cannot be empty")

        if name in self.__students:
            raise ValueError(f"{name} is already registered")

        self.__students.append(name)

    # Remove a student
    def remove_student(self, name):
        if name not in self.__students:
            raise ValueError(f"{name} is not registered")

        self.__students.remove(name)

    # Display all students
    def display_students(self):
        print(f"Course: {self.__course_name}")
        print(f"Course Code: {self.__course_code}")

        print("\nRegistered Students:")

        for i, student in enumerate(self.__students, start=1):
            print(f"{i}. {student}")

    # Count students
    def student_count(self):
        return len(self.__students)


# Create a course
course = Course("Advanced Programming", "APDS-06")

# Register five students
course.add_student("Visal")
course.add_student("Dara")
course.add_student("Sna")
course.add_student("Lina")
course.add_student("Vanna")

# Display information
course.display_students()

print(f"\nTotal Students: {course.student_count()}")

