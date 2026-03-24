# UC1 – Create Employee Class and Check Random Attendance

import random

class Employee:
    company_name = "BridgeLabz"

    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id
        self.attendance = "Absent"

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
        print("Attendance:", self.attendance)


# user input
name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))

# create object
employee1 = Employee(name, emp_id)

# check random attendance
employee1.check_attendance()

# display details
employee1.show_employee_details()