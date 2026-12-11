class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def show(self):
        print("Name:",self.name)
        print("age:",self.age)
class Student(Person):
    def __init__(self,name,age,rollno):
        self.rollno = rollno
        super().__init__(name,age)
    def study(self):
        print(self.name, "is studying")
    def show(self):
        super().show()
        print("Roll no:",self.rollno)
class Teacher(Person):
    def __init__(self,name,age,subject):
        self.subject = subject
        super().__init__(name,age)
    def show(self):
       super().show()
       print("Subject is:",self.subject)
t = Teacher("Nandini","Social",34)       
a = Student("Chaitra",21,101)
a.show()
t.show()
