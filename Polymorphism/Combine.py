class Animal:
    def sound(self):
        print("Some souund")
class Dog(Animal):
    def sound(self):
        print("Bow Bow")
class Cat(Animal):
    def sound(self):
        print("Meow Meow")
class Cow(Animal):
    def sound(self):
        print("Moo Moo")
class Bird:
    def sound(self):
        print("tweet tweet")
class Vehicle:
    def noise(self):
        print("Noise")
class Car(Vehicle):
    def noise(self):
        print("Wroom Wroom")
def vehicle_sound(y):
    y.noise()
vehicle_sound(Car())
animals = [Dog(), Cat(), Cow(), Bird()]

for a in animals:
    a.sound()

