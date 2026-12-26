class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def display_employees(self):
        for emp in self.employees:
            print("Name:", emp.name)
            print("Salary:", emp.salary)
            print("----------------")


e1 = Employee("Sahil", 25000)
e2 = Employee("Rahul", 30000)
e3 = Employee("Amit", 35000)

c = Company()

c.add_employee(e1)
c.add_employee(e2)
c.add_employee(e3)

c.display_employees()