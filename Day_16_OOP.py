# Object-Oriented Programming (OOP) is a coding style that organizes software around data (objects) rather than just functions and logic.
# To understand it step by step, imagine building a real-time Banking System (like an app for a bank in India such as HDFC or SBI).

# Step 1: Class and Object (The Blueprint and the Product)

# • Class: A blueprint or template. It defines what attributes (data) and methods (actions) something will have.
# • Object: An actual item created using that blueprint.

class BankAccount:
    pass    # An empty blueprint for now.

# Creating objects (actual accounts) from the blueprint
rahul_account = BankAccount()
priya_account = BankAccount()

# Step 2: The __init__ Method and Attributes (Adding Data)

# Every bank account needs specific details like an account holder's name and balance. 
# We use a special constructor method called __init__ to set up this data automatically when an object is created. 
# (self) refers to the specific object being created.

class BankAccount:
    def __init__(self, holder_name, initial_balance):
        self.holder_name = holder_name # Attribute
        self.balance = initial_balance # Attribute
        
# Creating objects with unique data
rahul_account = BankAccount("Rahul", 5000)
priya_account = BankAccount("Priya", 12000)

print(rahul_account.holder_name)  # Output: Rahul
print(priya_account.balance)      # Output: 12000


# Step 3: Methods (Adding Actions)

# Methods are functions defined inside a class that describe what the object can do
# Such as depositing or withdrawing money.

class BankAccount:
    def __init__(self, holder_name, initial_balance):
        self.holder_name = holder_name
        self.balance = initial_balance
    
    # Method to deposit money
    def deposite(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited. New balance: ₹{self.balance}")
        
    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn. Remaining balance: ₹{self.balance}")
        else:
            print("Insuficient funds!")
            
# Usnig the methods

rahul_account = BankAccount("Rahul", 5000)
rahul_account.deposite(2000)
rahul_account.withdraw(1000)

# Step 4: The Four Pillars of OOP

# 1. Encapsulation (Data Hiding)
# 2. Inheritance (Reusing Code)
# 3. Polymorphism (Many Forms)
# 4. Abstraction (Hiding Complexity)
