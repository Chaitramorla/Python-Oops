from abc import ABC, abstractmethod
class Payments(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class UPI(Payments):
    def pay(self, amount):
       print(f"Paid {amount} using UPI")
class Card(Payments):
    def pay(self, amount):
        print(f"Paid {amount} using Card")
class Cash(Payments):
    def pay(self, amount):
        print(f"paid {amount} using Cash")
u = UPI()
c = Card()
d = Cash()
payments = [UPI(), Card(), Cash()]
for p in payments:
    p.pay(500)
