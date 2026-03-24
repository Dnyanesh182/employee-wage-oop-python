# UC8 – Store Daily Wage Records and Use Iterator/Generator

import random

class Employee:
    company_name = "BridgeLabz"

    def __init__(self, name, emp_id, wage_per_hour, total_working_days):
        self.name = name
        self.emp_id = emp_id
        self.wage_per_hour = wage_per_hour
        self.total_working_days = total_working_days
        self._working_hours = 0
        self._attendance = "Absent"
        self._daily_wage = 0
        self._monthly_wage = 0
        self.daily_wage_records = []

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
        return self._daily_wage

    def calculate_monthly_wage(self):
        for day in range(1, self.total_working_days + 1):
            self.check_attendance()
            daily_wage = self.calculate_daily_wage()
            self.daily_wage_records.append(daily_wage)
            self._monthly_wage += daily_wage
            print(f"Day {day}: Attendance = {self._attendance}, Daily Wage = {daily_wage}")

    def get_wage_iterator(self):
        return iter(self.daily_wage_records)

    def wage_generator(self):
        for wage in self.daily_wage_records:
            yield wage

    def show_employee_summary(self):
        print("\nEmployee Summary")
        print("Company Name:", Employee.company_name)
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Employee Type:", self.__class__.__name__)
        print("Wage Per Hour:", self.wage_per_hour)
        print("Working Hours Per Day:", self._working_hours)
        print("Total Working Days:", self.total_working_days)
        print("Daily Wage Records:", self.daily_wage_records)
        print("Monthly Wage:", self._monthly_wage)


class FullTimeEmployee(Employee):
    def __init__(self, name, emp_id, wage_per_hour, total_working_days):
        super().__init__(name, emp_id, wage_per_hour, total_working_days)
        self._working_hours = 8


class PartTimeEmployee(Employee):
    def __init__(self, name, emp_id, wage_per_hour, total_working_days):
        super().__init__(name, emp_id, wage_per_hour, total_working_days)
        self._working_hours = 4


# user input
name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))
wage_per_hour = float(input("Enter wage per hour: "))
total_working_days = int(input("Enter total working days in month: "))
employee_type = int(input("Enter employee type (1 for Full Time, 2 for Part Time): "))

if employee_type == 1:
    employee1 = FullTimeEmployee(name, emp_id, wage_per_hour, total_working_days)
elif employee_type == 2:
    employee1 = PartTimeEmployee(name, emp_id, wage_per_hour, total_working_days)
else:
    print("Invalid employee type")
    exit()

employee1.calculate_monthly_wage()
employee1.show_employee_summary()

print("\nDaily Wages using Iterator:")
wage_iterator = employee1.get_wage_iterator()
for wage in wage_iterator:
    print(wage)

print("\nDaily Wages using Generator:")
for wage in employee1.wage_generator():
    print(wage)