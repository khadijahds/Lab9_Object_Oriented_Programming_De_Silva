
class Employee:
    def __init__(self, name, hourly_rate, hours_worked):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        regular_hours = min(self.hours_worked, 160)
        base_salary = regular_hours * self.hourly_rate

        overtime_hours = max(0, self.hours_worked - 160)
        overtime_pay = overtime_hours * self.hourly_rate * 1.5

        total_salary = base_salary + overtime_pay

        return base_salary, overtime_pay, total_salary


employees = []

while True:
    try:
        num_employees = int(input("Enter number of employees: "))
        if num_employees >= 1:
            break
        else:
            print("Please enter at least one employee.")
    except ValueError:
        print("Invalid input. Enter a whole number.")

for i in range(num_employees):
    print(f"\nEmployee {i + 1}")

    name = input("Enter employee name: ")

    while True:
        try:
            hourly_rate = float(input("Enter hourly wage: "))
            if hourly_rate >= 0:
                break
            else:
                print("Wage cannot be negative.")
        except ValueError:
            print("Invalid wage. Enter a number.")

    while True:
        try:
            hours_worked = float(input("Enter hours worked: "))
            if hours_worked >= 0:
                break
            else:
                print("Hours cannot be negative.")
        except ValueError:
            print("Invalid hours. Enter a number.")

    employee = Employee(name, hourly_rate, hours_worked)
    employees.append(employee)


print("\n=== Employee Payroll Summary ===")

for employee in employees:
    base_salary, overtime_pay, total_salary = employee.calculate_salary()

    print(f"\nEmployee Name: {employee.name}")
    print(f"Total Hours Worked: {employee.hours_worked}")
    print(f"Base Salary: {base_salary:.2f}")
    print(f"Overtime Pay: {overtime_pay:.2f}")
    print(f"Total Salary: {total_salary:.2f}")
