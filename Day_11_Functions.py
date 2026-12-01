# Functions
# A function in Python is a reusable block of code that performs a specific task only when it is called. 
# Instead of rewriting the same logic over and over, you package it once and reuse it whenever needed.

def greet(name):    # greet is the function name,name is a parameter that the function takes as input
    print(f"Welcome to the store, {name}!")

greet(input("Enter your name: "))  # Calling the function with user input as an argument

# return statement
# The return statement allows a function to send a value back to the caller.

def calculate_discount(price, discount_percentage):
    discount_amount = price * (discount_percentage / 100)
    return discount_amount  # Returns the calculated discount amount

# Example usage:
original_price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

final_discount = calculate_discount(original_price, discount_percent)
print(f"The discount amount is: ${final_discount:.2f}")

# *args and **kwargs:

# *args collects extra arguments into a tuple.
# **kwargs collects extra named arguments into a dictionary.
def create_order(customer_name, *items, **delivery_details):
    print(f"Order for: {customer_name}")
    print(f"Items bought: {items}")            # Tuple of items
    print(f"Delivery info: {delivery_details}") # Dictionary of details

# Pass any number of items and any custom delivery tags
create_order(
    "Priya",
    "Laptop", "Mouse", "USB Cable",
    city="Bengaluru", express=True
)
