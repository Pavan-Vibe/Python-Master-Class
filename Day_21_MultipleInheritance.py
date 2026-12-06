# Multiple Inheritance

# A single child class inherits features from two completely seperate parent classes

# Parant class 1
class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance
        
    def deposte(self, amount):
        self.balance += amount
        print(f"Deposited ₹{amount}. Balance: ₹{self.balance}")
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn ₹{amount}. Balance: ₹{self.balance}")
        else:
            print("Insuficient balance!")

# Parent class 2        
class RewardsProgram:
    def __init__(self, points=0):
        self.points = points
        
    def earn_points(self, amount):
        earned = int(amount // 100)     # 1 point per ₹100
        self.points = points
        print(f"Earned {earned} reward points. Total Points: {self.points}")
        
# Child class
class DigitalWallet(BankAccount, RewardsProgram):
    def __init__(self, holder, balance=0, points=0):
        BankAccount.__init__(self, holder, balance)
        RewardsProgram.__init__(self, points)
        
    def pay_merchant(self, merchant, amount):
        print(f"Paying ₹{amount} to {merchant}...")
        if amount <= self.balance:
            self.withdraw(amount)   # Inherited from BankAccount
            self.points(amount)     # Inherited from RewardProgram
        else:
            print("Payment failed: Insuficient balance!")
            
wallet = DigitalWallet("Aravindh", 10000, points=100)
wallet.deposte(2000)                        # From BankAccount
wallet.pay_merchant("Tech Store", 3500)     # Uses both BankAccount & RewardProgram