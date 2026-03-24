# UC4 – Initialize Employee Data through Constructor

import random

class Employee:
    company_name = "BridgeLabz"

    def __init__(self, name, emp_id, wage_per_hour, working_hours):
        self.name = name
        self.emp_id = emp_id
        self.wage_per_hour = wage_per_hour
        self.working_hours = working_hours
        self.attendance = "Absent"
        self.daily_wage = 0

    def check_attendance(self):
        is_present = random.randint(0, 1)
        if is_present == 1:
            self.attendance = "Present"
        else:
            self.attendance = "Absent"

    def calculate_daily_wage(self):
        if self.attendance == "Present":
            self.daily_wage = self.wage_per_hour * self.working_hours
        else:
            self.daily_wage = 0

    def show_employee_details(self):
        print("\nEmployee Details")
        print("Company Name:", Employee.company_name)
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Wage Per Hour:", self.wage_per_hour)
        print("Working Hours:", self.working_hours)
        print("Attendance:", self.attendance)
        print("Daily Wage:", self.daily_wage)


# user input
name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))
wage_per_hour = float(input("Enter wage per hour: "))
working_hours = int(input("Enter working hours per day: "))

# object creation with constructor initialization
employee1 = Employee(name, emp_id, wage_per_hour, working_hours)

# attendance check and wage calculation
employee1.check_attendance()
employee1.calculate_daily_wage()

# display details
employee1.show_employee_details()