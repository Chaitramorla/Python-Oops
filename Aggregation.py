class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def __str__(self):
        return f"{self.name} - {self.salary}"
class Department:
    def __init__(self, dept_name):
        self.dept_name = dept_name
        self.employees = []
    def add_employee(self, emp):
        self.employees.append(emp)
    def show_all(self):
        print("Department:",self.dept_name)
        for emp in self.employees:
            print(emp)
e1 = Employee("Chaitra", 50000)
e2 = Employee("Arjun", 60000)
e3 = Employee("Nitya", 70000)
d1 = Department("CSE")
d1.add_employee(e1)
d1.add_employee(e2)
d1.add_employee(e3)
d1.show_all()
del d1
print(e1)
