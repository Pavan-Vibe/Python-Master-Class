# Hierarchical Inheritance

# Hierarchical Inheritance occurs when multiple child class inherit from the same single parent class.

# Parent class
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
            print(f"Withdrawn ₹{amount}. Balance: ₹{self.balance}")
        else:
            print("Insuficient balance!")
            
# Child class 1
class SavingsAccount(BankAccount):
    def __init__(self, holder, balance=0, interest_rate=0.08):
        super().__init__(holder, balance)
        self.interest_rate = interest_rate
        
    def add_interest(self):
        interest = self.balance * self.interest_rate
        print(f"Adding annual interest...")
        self.deposite(interest)
        
# Child class 2
class CurrentAccount(BankAccount):
    def __init__(self, holder, balance=0, overdraft_limit=5000):
        super().__init__(holder, balance)
        self.overdraft_limit = overdraft_limit
    # Overriding withdraw()    
    def withdraw(self, amount):
        if amount <= (self.balance + self.overdraft_limit):
            self.balance -= amount
            print(f"Withdrawn ₹{amount}. Balance: ₹{self.balance}")
        else:
            print("Exceeded overdraft limit!")
            
# Savings Account Object
savings = SavingsAccount("Aravindh", 10000)
savings.add_interest()
savings.withdraw(1000)

print("-" * 40)

# Current Account Object
current = CurrentAccount("Aravindh Enterprises", 100000, overdraft_limit=10000)
current.deposite(5000)
current.withdraw(200000)