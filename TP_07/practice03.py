'''
 Practice 3: University Course System
Objective: Practice multiple inheritance.
Tasks:
1. Create a class named TheoryCourse.
2. Create a method study_theory().
3. Create a class named PracticalCourse.
4. Create a method do_practice().
5. Create a child class named DataScienceCourse.
6. Inherit from both parent classes.
7. Create a method course_info().
8. Display all inherited methods
'''

class TheoryCourse:

    def study_theory(self):
        return "Studying mathematical theory"

class PracticalCourse:

    def do_practice(self):
        return "Performing practical programming"

class DataScienceCourse(TheoryCourse, PracticalCourse):

    def course_info(self):
        return "Data Science"

course = DataScienceCourse()

print(course.study_theory())
print(course.do_practice())
print(course.course_info())