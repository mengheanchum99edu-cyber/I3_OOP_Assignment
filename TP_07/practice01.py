'''
Practice 1: Employee Management System
Objective: Practice single inheritance and method overriding.
Tasks:
1. Create a parent class named Employee.
2. Define attributes name and salary.
3. Create a method display_info().
4. Create a child class named Manager.
5. Add an attribute department.
6. Override display_info().
7. Create another child class named Developer.
8. Add an attribute programming_language.
9. Override display_info().
10. Create objects and display their information

'''
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        return (
            f"Employee   : {self.name}\n"
            f"Salary     : {self.salary}\n"
        )

class Manager(Employee):
    def __init__(self, name , salary , department):
        super().__init__(name , salary)
        self.department = department

    def display_info(self):
        return (
            f"Employee       : {self.name}\n"
            f"Salay          : {self.salary}\n"
            f"Department     : {self.department}\n"
        )
class Developer(Employee):
    def __init__(self, name , salary, programming_language):
        super().__init__(name , salary)
        self.programming_language = programming_language

    def display_info(self):
        return(
            f"Employee    : {self.name}\n"
            f"Salary      : {self.salary}\n"
            f"Programming Language : {self.programming_language}"
        )

employee1 = Manager("Visal", 1500, "Data Science")
employee2 = Developer("Dara" , 1200, "Python")

print(employee1.display_info())
print()
print(employee2.display_info())
