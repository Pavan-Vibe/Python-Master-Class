# Multi-Level Inheritance

# Multi-level inheritance is a chain of inheritance where a child class becomes the parent for another class.
class BankAccount:      # Grandparent
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance
        
    def deposite(self, amount):
        self.balance += amount
        print(f"Deposited ₹{amount}. Balance: ₹{self.balance}")
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn ₹{amount}. Balance ₹{self.balance}")
        else:
            print("Insuficient balance!")
            
class SavingsAccount(BankAccount):      # Parent
    def __init__(self, holder, balance=0, interest_rate=0.08):
        super().__init__(holder, balance)
        self.interest_rate = interest_rate
        
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.deposite(interest)


class PremiumSavingsAccount(SavingsAccount):        # Child
    def __init__(self, holder, balance=0, interest_rate=0.08, welcome_bonus=500):
        super().__init__(holder, balance, interest_rate)
        self.welcome_bonus = welcome_bonus
        
    def claim_bonus(self):
        print("Claiming welcome bonus...")
        self.deposite(self.welcome_bonus)
        
# Create PremiumSavingsAccount object
premium = PremiumSavingsAccount("Aravindh", 10000)

premium.claim_bonus()   # Defined in Child(PremiumSavingsAccount)
premium.add_interest()  # Inherited from Parent(SavingsAccount)
premium.withdraw(2000)  # Inherited from Grandparent(BankAccount)