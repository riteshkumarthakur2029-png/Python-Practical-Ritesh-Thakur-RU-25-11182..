"""Unit 3 - University payroll using inheritance and polymorphism."""

class Employee:
    def __init__(self, employee_id, name, department):
        self.employee_id = employee_id
        self.name = name
        self.department = department

    def calculate_salary(self):
        raise NotImplementedError("Subclass must implement calculate_salary().")

    def display(self):
        print(f"{self.employee_id} | {self.name} | {self.department} | Salary: ₹{self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, department, monthly_salary, allowance=0):
        super().__init__(employee_id, name, department)
        self.monthly_salary, self.allowance = monthly_salary, allowance

    def calculate_salary(self):
        return self.monthly_salary + self.allowance

class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, department, hourly_rate, hours):
        super().__init__(employee_id, name, department)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, employee_id, name, department, stipend):
        super().__init__(employee_id, name, department)
        self.stipend = stipend

    def calculate_salary(self):
        return self.stipend

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav Sharma", "Computer Science", 42000, 5000),
        PartTimeEmployee("E102", "Meera Singh", "Library", 350, 60),
        Intern("E103", "Kabir Verma", "IT Support", 10000),
    ]
    print("===== UNIVERSITY PAYROLL =====")
    for employee in employees:
        employee.display()
    print("Total monthly payout: ₹{:.2f}".format(sum(emp.calculate_salary() for emp in employees)))

if __name__ == "__main__":
    main()
