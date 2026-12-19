# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 3
# Question: 3.2 - University Employee & Payroll System


class Employee:

  def __init__(
      self, emp_id: str, name: str, department: str, base_salary: float
  ):
    self.emp_id = emp_id
    self.name = name
    self.department = department
    self.base_salary = base_salary

  def calculate_salary(self) -> float:
    return self.base_salary

  def display_info(self) -> str:
    return (
        f"[{self.emp_id}] {self.name} ({self.department}) -> Rs."
        f" {self.calculate_salary():.2f}"
    )


class FullTimeEmployee(Employee):

  def __init__(
      self,
      emp_id: str,
      name: str,
      department: str,
      base_salary: float,
      hra: float,
      da: float,
      bonus: float,
  ):
    super().__init__(emp_id, name, department, base_salary)
    self.hra = hra
    self.da = da
    self.bonus = bonus

  def calculate_salary(self) -> float:
    return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):

  def __init__(
      self,
      emp_id: str,
      name: str,
      department: str,
      hourly_rate: float,
      hours_worked: int,
  ):
    super().__init__(emp_id, name, department, 0.0)
    self.hourly_rate = hourly_rate
    self.hours_worked = hours_worked

  def calculate_salary(self) -> float:
    return self.hourly_rate * self.hours_worked


class Intern(Employee):

  def __init__(
      self,
      emp_id: str,
      name: str,
      department: str,
      stipend: float,
      attendance_factor: float,
  ):
    super().__init__(emp_id, name, department, stipend)
    self.attendance_factor = attendance_factor

  def calculate_salary(self) -> float:
    return self.base_salary * self.attendance_factor


def main():
  employees = [
      FullTimeEmployee(
          "E101", "Dr. A. Sharma", "CSE", 70000, 14000, 7000, 5000
      ),
      PartTimeEmployee("E102", "Neha Singh", "Maths", 600, 45),
      Intern("E103", "Pankaj Kumar", "AI Lab", 15000, 0.95),
  ]

  print("=== Monthly University Payroll Report ===")
  total_expenditure = 0.0
  for emp in employees:
    print(emp.display_info())
    total_expenditure += emp.calculate_salary()
  print("-" * 45)
  print(f"Total Monthly Expenditure: Rs. {total_expenditure:.2f}")


if __name__ == "__main__":
  main()