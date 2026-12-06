# Single Inheritance

# When one child class inherits attributes and methods from only one parent class.
# 1. Parent class holds shared logic
# 2. Child class passes one parent in parenthesis
# 3. super() initializes parent data
# 4. Child adds its own behaviour

class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance
        
    def deposite(self, amount):
        self.balance += amount
        print(f"Deposited ₹{amount}. Balance: ₹{self.balance}")
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn ₹{amount}. Balance: {self.balance}")
        else:
            print("Insuficient balance!")
            
class SavingsAccount(BankAccount):
    def __init__(self, holder, balance=0, interest_rate=0.08):
        super().__init__(holder, balance)
        self.interest_rate = interest_rate
        
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.deposite(interest)
        
acc = SavingsAccount("Aravindh", 10000)
acc.deposite(2000)
acc.add_interest()
acc.withdraw(1000)