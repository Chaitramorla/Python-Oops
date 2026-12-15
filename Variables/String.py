class Employee:
    company = "TCS"
    def __init__(self,name,salary):
        if Employee.is_valid_salary(salary):
            self.name = name
            self.salary = salary
        else:
            raise ValueError("Invalid salary")
    def show(self):
        print(self)
    def give_raise(self, amount):
        self.salary = self.salary + amount
    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name
    @classmethod
    def from_string(cls, text):
        name, salary = text.split("-")
        return cls(name, int(salary))
    @staticmethod
    def is_valid_salary(amount):
        return amount > 0
    def __str__(self):
        return f"{self.name} earns {self.salary}"
print(Employee.is_valid_salary(4000))
print(Employee.is_valid_salary(-12))
e1 = Employee("Chaitra",50000)
e2 = Employee("Arjun",100000)
e3 = Employee.from_string("Arjun-30000")
e4 = Employee("Ravi",50000)
try:
    e5 = Employee("Sita", -500)
    e5.show()
except ValueError as err:
    print("Error:" , err)
e4.show()
Employee.change_company("Google")
print(e1)
print(e2)
e1.give_raise(6000)
e2.give_raise(4000)
e1.show()
e2.show()
e3.show()
