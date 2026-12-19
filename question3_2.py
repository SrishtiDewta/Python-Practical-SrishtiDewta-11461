# Program: Employee Payroll Management System

# Base Class
class Employee:

    def __init__(self, emp_id, name, department, base_salary):

        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):

        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Base Salary: Rs.", self.base_salary)


# Subclass 1: Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 base_salary, hra, da, bonus):

        super().__init__(emp_id, name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    # Method Overriding
    def calculate_salary(self):

        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):

        super().display_info()

        print("HRA: Rs.", self.hra)
        print("DA: Rs.", self.da)
        print("Bonus: Rs.", self.bonus)
        print("Monthly Salary: Rs.", self.calculate_salary())


# Subclass 2: Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):

        super().__init__(
            emp_id, name, department, 0
        )

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Method Overriding
    def calculate_salary(self):

        return self.hourly_rate * self.hours_worked

    def display_info(self):

        super().display_info()

        print("Hourly Rate: Rs.", self.hourly_rate)
        print("Hours Worked:", self.hours_worked)
        print("Monthly Salary: Rs.", self.calculate_salary())


# Subclass 3: Intern
class Intern(Employee):

    def __init__(self, emp_id, name, department,
                 stipend, attendance_factor):

        super().__init__(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    # Method Overriding
    def calculate_salary(self):

        return self.stipend * self.attendance_factor

    def display_info(self):

        super().display_info()

        print("Fixed Stipend: Rs.", self.stipend)
        print("Attendance Factor:", self.attendance_factor)
        print("Monthly Salary: Rs.", self.calculate_salary())


# List to store mixed employee objects
employees = []


# Create Employee Objects
employees.append(
    FullTimeEmployee(
        101, "Srishti", "IT",
        30000, 5000, 3000, 2000
    )
)

employees.append(
    PartTimeEmployee(
        102, "Rahul", "Marketing",
        200, 80
    )
)

employees.append(
    Intern(
        103, "Aastha", "Development",
        10000, 0.90
    )
)


# Polymorphic Monthly Payroll Report
def generate_payroll_report():

    total_expenditure = 0

    print("\n========== MONTHLY PAYROLL REPORT ==========")

    for emp in employees:

        # Polymorphism
        salary = emp.calculate_salary()

        emp.display_info()

        total_expenditure += salary

        print("--------------------------------")

    print("\nTotal Employees:", len(employees))

    print("Total Monthly Expenditure: Rs.",
          total_expenditure)

    print("============================================")


# Main Menu
while True:

    print("\n========== EMPLOYEE MANAGEMENT ==========")
    print("1. Display All Employees")
    print("2. Generate Payroll Report")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        for emp in employees:
            emp.display_info()
            print("-----------------------------")

    elif choice == "2":

        generate_payroll_report()

    elif choice == "3":

        print("Exiting Employee Management System.")
        break

    else:

        print("Invalid choice! Please try again.")