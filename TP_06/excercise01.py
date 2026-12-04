'''
 Practice 1: Employee Salary Management
Objective: Practice private attributes, getters, setters, and salary validation.
Tasks:
1. Create a class named Employee.
2. Define private attributes: __name, __position, and __salary.
3. Create getter methods for all attributes.
4. Create a setter method set_salary().
5. Ensure salary cannot be negative.
6. Create a method display_info().
7. Implement __str__().
8. Create at least three employees.
'''




class Employee:
    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.__salary = 0
        self.set_salary(salary)

    # Getter methods
    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    # Setter method
    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = salary

    # Display employee information
    def display_info(self):
        return (
            f"Employee Name: {self.__name}\n"
            f"Position: {self.__position}\n"
            f"Salary: {self.__salary}"
        )

    # String representation
    def __str__(self):
        return (
            f"Employee Name: {self.__name}\n"
            f"Position: {self.__position}\n"
            f"Salary: {self.__salary}"
        )


# Create three employees
employee1 = Employee("Visal", "Lecturer", 800)
employee2 = Employee("Dara", "Developer", 1000)
employee3 = Employee("Sokha", "Data Analyst", 1200)


# Display employee information
for i, employee in enumerate(
    [employee1, employee2, employee3], start=1
):
    print(i)
    print(employee.display_info())
    print()


print()
print("# Test getter")
print("Employee Name:", employee1.get_name())

print()
print("# Test setter")
employee1.set_salary(900)
print("Updated Salary:", employee1.get_salary())

print()
print("# Test __str__()")
print(employee2)


''''
Question 1: Why should salary be private?

Answer:

1.Salary should be private to protect employee information and prevent unauthorized changes.
We use getter and setter methods to control access to salary.

Question 2: What validation should be applied to salary?

Answer:

2.Salary must not be negative. We should check whether salary is less than zero before updating it. 
If it is negative, we raise a ValueError.
'''





