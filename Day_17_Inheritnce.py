# Inheritance

# Inheritance lets a new class (child class) reuse and build upon the attrubutes and methods of an existing class (parent class).
# It models an "is-a" relationship (e.g., a Savings Account is a Bank Account)

# Step 1: Create the Parent Class

# First, define the base BankAccount class containing the common attributes (holder, balance) and methods (deposit).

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

# Step 2: Create the Child Class

# Next, create a specialized SavingsAccount class.
# Pass BankAccount inside parentheses class SavingsAccount(BankAccount): to inherit everything from the parent.
# Use super().__init__() to let the parent class handle setting up holder and balance, while the child class dds its own unique (add_interest).

class SavingsAccount(BankAccount):
    def __init__(self, holder, balance=-0, interest_rate=0.08):
        # Calls BankAccount's __init__ to set holder and balance
        super().__init__(holder, balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.deposite(interest) # Reusing the parent's deposite method.

# Step 3: Create Objects and Run the Code

# Now, instantiate objects from your child classes and see how they use both inherited and custom methods.

savings = SavingsAccount("Aravindh", 10000)
savings.deposite(5000)
savings.add_interest()
savings.withdraw(1000)