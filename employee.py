# UC9 – Validate Employee Input with Typing and Pydantic

import random
from typing import Iterator, Generator
from pydantic import BaseModel, field_validator


class EmployeeInput(BaseModel):
    name: str
    emp_id: int
    wage_per_hour: float
    total_working_days: int
    employee_type: int

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Employee name cannot be empty")
        return value

    @field_validator("emp_id")
    @classmethod
    def validate_emp_id(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("Employee ID must be greater than 0")
        return value

    @field_validator("wage_per_hour")
    @classmethod
    def validate_wage(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("Wage per hour must be greater than 0")
        return value

    @field_validator("total_working_days")
    @classmethod
    def validate_working_days(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("Total working days must be greater than 0")
        return value

    @field_validator("employee_type")
    @classmethod
    def validate_employee_type(cls, value: int) -> int:
        if value not in [1, 2]:
            raise ValueError("Employee type must be 1 for Full Time or 2 for Part Time")
        return value


class Employee:
    company_name: str = "BridgeLabz"

    def __init__(self, name: str, emp_id: int, wage_per_hour: float, total_working_days: int) -> None:
        self.name: str = name
        self.emp_id: int = emp_id
        self.wage_per_hour: float = wage_per_hour
        self.total_working_days: int = total_working_days
        self._working_hours: int = 0
        self._attendance: str = "Absent"
        self._daily_wage: float = 0
        self._monthly_wage: float = 0
        self.daily_wage_records: list[float] = []

    def check_attendance(self) -> None:
        is_present: int = random.randint(0, 1)
        if is_present == 1:
            self._attendance = "Present"
        else:
            self._attendance = "Absent"

    def calculate_daily_wage(self) -> float:
        if self._attendance == "Present":
            self._daily_wage = self.wage_per_hour * self._working_hours
        else:
            self._daily_wage = 0
        return self._daily_wage

    def calculate_monthly_wage(self) -> None:
        for day in range(1, self.total_working_days + 1):
            self.check_attendance()
            daily_wage: float = self.calculate_daily_wage()
            self.daily_wage_records.append(daily_wage)
            self._monthly_wage += daily_wage
            print(f"Day {day}: Attendance = {self._attendance}, Daily Wage = {daily_wage}")

    def get_wage_iterator(self) -> Iterator[float]:
        return iter(self.daily_wage_records)

    def wage_generator(self) -> Generator[float, None, None]:
        for wage in self.daily_wage_records:
            yield wage

    def show_employee_summary(self) -> None:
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
    def __init__(self, name: str, emp_id: int, wage_per_hour: float, total_working_days: int) -> None:
        super().__init__(name, emp_id, wage_per_hour, total_working_days)
        self._working_hours = 8


class PartTimeEmployee(Employee):
    def __init__(self, name: str, emp_id: int, wage_per_hour: float, total_working_days: int) -> None:
        super().__init__(name, emp_id, wage_per_hour, total_working_days)
        self._working_hours = 4


try:
    employee_data = EmployeeInput(
        name=input("Enter employee name: "),
        emp_id=int(input("Enter employee ID: ")),
        wage_per_hour=float(input("Enter wage per hour: ")),
        total_working_days=int(input("Enter total working days in month: ")),
        employee_type=int(input("Enter employee type (1 for Full Time, 2 for Part Time): "))
    )

    if employee_data.employee_type == 1:
        employee1 = FullTimeEmployee(
            employee_data.name,
            employee_data.emp_id,
            employee_data.wage_per_hour,
            employee_data.total_working_days
        )
    else:
        employee1 = PartTimeEmployee(
            employee_data.name,
            employee_data.emp_id,
            employee_data.wage_per_hour,
            employee_data.total_working_days
        )

    employee1.calculate_monthly_wage()
    employee1.show_employee_summary()

    print("\nDaily Wages using Iterator:")
    for wage in employee1.get_wage_iterator():
        print(wage)

    print("\nDaily Wages using Generator:")
    for wage in employee1.wage_generator():
        print(wage)

except ValueError:
    print("Invalid input. Please enter correct numeric values.")

except Exception as e:
    print("Validation Error:", e)