'''
 Practice 4: Employee Management
Objective: Practice class methods, instance methods, and class attributes.
Tasks:
1. Create a class named Employee.
2. Define a class attribute company = "ITC".
3. Define a class attribute employee_count = 0.
4. Define a constructor with name, position, and salary.
5. Increase the employee count whenever an object is created.
6. Create an instance method display_info().
7. Create a class method get_employee_count().
8. Create at least four employees.
9. Display all employee information and the total number of employees.
'''


class Employee:
    company = "ITC"
    employee_count = 0

    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary
        Employee.employee_count += 1

    def display_info(self):
        return (
            f"Employee     : {self.name}\n"
            f"Position     : {self.position}\n"
            f"Salary       : {self.salary}\n"
        )

    @classmethod
    def get_employee_count(cls):
        return cls.employee_count


employee1 = Employee("Menghean", "Data Scientist", 1300)
employee2 = Employee("Dara", "IT", 1200)
employee3 = Employee("Chana", "Manager", 1300)
employee4 = Employee("Seyha", "AI Engineer", 1300)

print("Company:", Employee.company)

for i, em in enumerate(
    [employee1, employee2, employee3, employee4], start=1
):
    print(f"\nEmployee {i}")
    print(em.display_info())

print(f"Total Employee : {Employee.get_employee_count()}")
