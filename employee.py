# UC6 – Extend Employee Types Using Inheritance

import random

class Employee:
    company_name = "BridgeLabz"

    def __init__(self, name, emp_id, wage_per_hour):
        self.name = name
        self.emp_id = emp_id
        self.wage_per_hour = wage_per_hour
        self._working_hours = 0
        self._attendance = "Absent"
        self._daily_wage = 0

    def check_attendance(self):
        is_present = random.randint(0, 1)
        if is_present == 1:
            self._attendance = "Present"
        else:
            self._attendance = "Absent"

    def calculate_daily_wage(self):
        if self._attendance == "Present":
            self._daily_wage = self.wage_per_hour * self._working_hours
        else:
            self._daily_wage = 0

    def show_employee_details(self):
        print("\nEmployee Details")
        print("Company Name:", Employee.company_name)
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Employee Type:", self.__class__.__name__)
        print("Wage Per Hour:", self.wage_per_hour)
        print("Working Hours:", self._working_hours)
        print("Attendance:", self._attendance)
        print("Daily Wage:", self._daily_wage)


class FullTimeEmployee(Employee):
    def __init__(self, name, emp_id, wage_per_hour):
        super().__init__(name, emp_id, wage_per_hour)
        self._working_hours = 8


class PartTimeEmployee(Employee):
    def __init__(self, name, emp_id, wage_per_hour):
        super().__init__(name, emp_id, wage_per_hour)
        self._working_hours = 4


# user input
name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))
wage_per_hour = float(input("Enter wage per hour: "))
employee_type = int(input("Enter employee type (1 for Full Time, 2 for Part Time): "))

if employee_type == 1:
    employee1 = FullTimeEmployee(name, emp_id, wage_per_hour)
elif employee_type == 2:
    employee1 = PartTimeEmployee(name, emp_id, wage_per_hour)
else:
    print("Invalid employee type")
    exit()

# attendance check and wage calculation
employee1.check_attendance()
employee1.calculate_daily_wage()

# display details
employee1.show_employee_details()