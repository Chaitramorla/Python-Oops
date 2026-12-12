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
def animals_sound(x):
    x.sound()
animals_sound(Dog())
animals_sound(Cat())
animals_sound(Cow())
animals_sound(Bird())


