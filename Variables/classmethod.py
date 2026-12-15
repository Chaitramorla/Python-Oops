class Employee:
    company = "TCS"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def show(self):
        print(f"{self.name} earns {self.salary} at {self.company}")
    def give_raise(self, amount):
        self.salary = self.salary + amount
    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name
    @classmethod
    def from_string(cls, text):
        name, salary = text.split("-")
        return cls(name, int(salary))
e1 = Employee("Chaitra",50000)
e2 = Employee("Arjun",100000)
Employee.change_company("Google")
e1.show()
e2.show()
e1.give_raise(6000)
e2.give_raise(4000)
e1.show()
e2.show()
