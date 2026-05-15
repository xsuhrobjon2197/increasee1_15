#3-m
class Bankaccount:
    def __init__(self, owner, balance, pin):
        self.owner = owner
        self._balance = balance
        self._pin = pin
        
    def deposit(self, x):
        self.x = x
        print(f"{self.x}")
    
    def withdraw(self, pin, x):
        print(f"{self._pin} {self.x}")
        
    def check_balance(self):
        print(f"normal")

b1 = Bankaccount("Ali", 33, 999)
b1.deposit(23)
b1.withdraw(998, 23)
b1.check_balance()
