class Address:
    def __init__(self, city, pincode):
        self.city = city
        self.pincode = pincode
    def display(self):
        print(f"City: {self.city}")
        print(f"Pincode: {self.pincode}")
class Employee:
    def __init__(self, name, salary, city, pincode):
        self.name = name
        self.salary = salary
        self.address = Address(city, pincode)
    def show(self):
        print(f"Name: {self.name} Salary: {self.salary}")
        self.address.display()
e1 = Employee("Chaitra",50000,"Machilipatnam",23456)
e1.show()
print(e1.address.city)
        
    
