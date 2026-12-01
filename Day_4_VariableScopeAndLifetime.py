"""
Variable Scope and Lifetime in Python

variable scope = accessibility of a variable in different parts of the program
variable lifetime = the duration for which a variable exists in memory

L --> E --> G --> B

"""

# Local (L). 
# Variables created inside a function or lambda. 
# They can only be used inside that specific function.

def my_function():
    local_variable = "I am local"  # This variable is local to my_function
    print(local_variable)           # Output: I am local
    
my_function()


# Enclosing (E). 
# Variables in the local scope of an outer function when you have nested functions.

def outer_function():
    enclosing_variable = "I am enclosing"  # This variable is in the enclosing scope
    
    def inner_function():
        print(enclosing_variable)  # Accessing the enclosing variable
        
    inner_function()  # Output: I am enclosing

outer_function()

# Global (G). 
# Variables declared at the top level of a script or module. 
# They can be read from anywhere in the file.

global_variable = "I am global"  # This variable is global

def access_global():
    print(global_variable)  # Accessing the global variable

access_global()

# Built-in (B). 
# Predefined names in Python, such as print(), len(), and sum().

print("Namaste")  # Accessing the global variable from the built-in scope
len([1, 2, 3])  # Using the built-in len() function
sum([1, 2, 3])  # Using the built-in sum() function


# GLOBAL SCOPE & LIFETIME
# Lives as long as the app server is running; accessible everywhere.
GST_RATE = 0.18  

def process_order(cart_total):
    # ENCLOSING SCOPE
    # Lives only while this specific order is being processed.
    delivery_fee = 40  

    def calculate_final_bill():
        # LOCAL SCOPE
        # Temporary discount variable; created and destroyed immediately after calculation.
        promo_discount = 50  
        
        # Uses Built-in (round), Local (promo_discount), Enclosing (delivery_fee), and Global (GST_RATE)
        tax = round(cart_total * GST_RATE, 2)
        final_amount = (cart_total + tax + delivery_fee) - promo_discount
        return final_amount

    total_payable = calculate_final_bill()
    
    # print(promo_discount) -> ERROR! promo_discount's lifetime ended when calculate_final_bill() finished.
    return f"Total Payable: ₹{total_payable}"

# Simulate a customer placing an order
print(process_order(500))  # Output: Total Payable: ₹515.0

# print(delivery_fee) -> ERROR! delivery_fee is out of scope and no longer in memory.
