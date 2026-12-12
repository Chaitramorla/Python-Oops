class Calculator:
    def __init__(self, value):
        self.value = value
    def __str__(self):
        return f"value: {self.value}"
    def __add__(self,other):
        return Calculator(self.value + other.value)
    def __sub__(self,other):
        return Calculator(self.value - other.value)
    def __mul__(self,other):
        return Calculator(self.value * other.value)
    def __truediv__(self,other):
        return Calculator(self.value / other.value)
a = Calculator(10)
b = Calculator(3)
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a + b + b)
