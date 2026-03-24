# UC2 – Add Employee Details Using Class and Instance Variables

import random

class Employee:
    company_name = "BridgeLabz"   # class variable

    def __init__(self, name, emp_id, wage_per_hour):
        self.name = name                  # instance variable
        self.emp_id = emp_id              # instance variable
        self.wage_per_hour = wage_per_hour  # instance variable
        self.attendance = "Absent"        # instance variable

    def check_attendance(self):
        is_present = random.randint(0, 1)
        if is_present == 1:
            self.attendance = "Present"
        else:
            self.attendance = "Absent"

    def show_employee_details(self):
        print("\nEmployee Details")
        print("Company Name:", Employee.company_name)
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Wage Per Hour:", self.wage_per_hour)
        print("Attendance:", self.attendance)


# user input
name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))
wage_per_hour = float(input("Enter wage per hour: "))

# create object
employee1 = Employee(name, emp_id, wage_per_hour)

# check random attendance
employee1.check_attendance()

# display details
employee1.show_employee_details()