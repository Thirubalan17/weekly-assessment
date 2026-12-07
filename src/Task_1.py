import csv

# Reading data from employees.csv
employees = []
with open("../data/employees.csv", mode="r", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

## Bonus function
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options and result > options["cap"]:
        return options["cap"]
    return result

## Custom Error, Employee, and Manager classes
class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, Team Size: {self.team_size}"

## List comprehension, map/lambda, and filter
above_50k = [e["name"] for e in employees if e["salary"] > 50000]
raised = list(map(lambda e: round(e["salary"] * 1.10, 2), employees))
chennai = [e["name"] for e in filter(lambda e: e["city"] == "Chennai", employees)]

print("Above 50000:", above_50k)
print("Chennai:", chennai)

## Catching InvalidSalaryError
try:
    emp = Employee("Test", -500)
except InvalidSalaryError as err:
    print("Error:", err)
finally:
    print("Transaction finished")

## Loop with continue and break
for e in employees:
    if e["salary"] == 0:
        continue
    if e["salary"] > 85000:
        break
