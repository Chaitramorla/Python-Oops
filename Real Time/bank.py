class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def display_details(self):
        print("Account Holder: ",self.account_holder)
        print("Account Number: ",self.account_number)
        print("Balance: ",self.balance)
    def deposit(self,amount):
        if amount > 0:
            self.balance = self.balance + amount
        else:
            print("The amount must be greater than 0")
    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount <= self.balance:
            self.balance = self.balance - amount
        else:
            print("No Sufficient money")
class SavingsAccount(BankAccount):
    def __init__(self,account_holder, account_number, balance, interest_rate):
        self.interest_rate = interest_rate
        self.interest = 0
        super().__init__( account_holder, account_number, balance)
    def calculate_interest(self):
        self.interest = self.balance * (self.interest_rate / 100)
    def display_details(self):
        super().display_details()
        print("Interest amount: ",self.interest)
b = BankAccount("Chaitra",123345,50000)
b.display_details()
b.deposit(8000)
b.display_details()
b.withdraw(500)
b.display_details()
s = SavingsAccount("Chaitra",12345,50000,5)
s.calculate_interest()
s.display_details()
        # TODO: write code...
        
