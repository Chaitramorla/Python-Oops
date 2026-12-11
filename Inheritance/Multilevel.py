class Animal:
    def __init__(self,name):
        self.name = name
    def eat(self):
        print(self.name,"is eating")
    def show(self):
        print(self.name)
class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed = breed
    def bark(self):
        print(self.name,"is barking")
    def show(self):
        super().show()
        print("breed",self.breed)
class Puppy(Dog):
    def __init__(self,name,breed,age):
        super().__init__(name,breed)
        self.age = age
    def weep(self):
        print(self.name,"is weeping")
    def show(self):
        super().show()
        print("age is", self.age)
p = Puppy("Maxi","Labradoe",3)
p.show()
