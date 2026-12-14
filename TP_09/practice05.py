
# Class: Employee
class Employee:

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary


# Class: Department
class Department:

    def __init__(self, department_name):
        self.department_name = department_name
        self.employees = []

    # Add Employee
    def add_employee(self, employee):

        self.employees.append(employee)

        print(f"{employee.name} added to "
              f"{self.department_name}.")

    # Remove Employee
    def remove_employee(self, employee_id):

        for employee in self.employees:

            if employee.employee_id == employee_id:
                self.employees.remove(employee)
                print(f"{employee.name} removed successfully.")
                return

        print("Employee not found!")

    # Calculate Total Salary
    def calculate_total_salary(self):

        return sum(
            employee.salary for employee in self.employees
        )

    # Find Employee
    def find_employee(self, employee_id):

        for employee in self.employees:

            if employee.employee_id == employee_id:
                return employee

        return None

    # Display Employees
    def display_employees(self):

        print(f"\n=== {self.department_name} Department ===")

        for employee in self.employees:

            print(
                f"ID: {employee.employee_id}, "
                f"Name: {employee.name}, "
                f"Salary: ${employee.salary}"
            )


# Class: Company
class Company:

    def __init__(self, name):
        self.name = name
        self.departments = []

    # Add Department
    def add_department(self, department):

        self.departments.append(department)

        print(f"{department.department_name} department added.")

    # Display Departments
    def display_departments(self):

        print(f"\n=== {self.name} Company ===")

        for department in self.departments:
            department.display_employees()

            print(
                "Total Salary: $",
                department.calculate_total_salary()
            )


# Create Objects
company = Company("ABC Company")

# Create Departments
it_department = Department("IT")
hr_department = Department("HR")

# Create Employees
employee1 = Employee("E001", "Menghean", 1000)
employee2 = Employee("E002", "John", 1200)
employee3 = Employee("E003", "Dara", 900)

# Add Employees
it_department.add_employee(employee1)
it_department.add_employee(employee2)

hr_department.add_employee(employee3)

# Add Departments to Company
company.add_department(it_department)
company.add_department(hr_department)

# Display Company Information
company.display_departments()

# Find Employee
found = it_department.find_employee("E001")

if found:
    print("\nEmployee Found:", found.name)
else:
    print("\nEmployee Not Found!")

# Remove Employee
it_department.remove_employee("E002")

# Display Again
company.display_departments()
