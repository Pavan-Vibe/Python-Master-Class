# Type casting and checking in Python

# Type Casting:
# Converting one data type to another.

# Example of type casting:
# Converting an integer to a float
x = 5
y = float(x)
print(y)  # Output: 5.0
print(type(y))  # Output: <class 'float'>

# Implicit type casting:
# Python automatically converts one data type to another in certain situations.
items = 10          # int
price_per_item = 2.5  # float
total_cost = items * price_per_item  # int * float results in float
print(total_cost)  # Output: 25.0

# Explicit type casting:
# You manually convert one data type to another using functions like int(), float(), str(), etc.
z = 3.14
w = int(z)
print(w)  # Output: 3
print(type(w))  # Output: <class 'int'>

# Type Checking:
# Checking the data type of a variable using the type() function.
print(type(x))  # Output: <class 'int'>
print(type(y))  # Output: <class 'float'>

# isinstance() function:
# Checking if a variable is of a specific type.
print(isinstance(x, int))  # Output: True
print(isinstance(y, (int, float)))  # Output: True

# Real-Time Example: E-Commerce Checkout System

# Simulated raw data from a checkout form / API payload
cart_data = {
    "item": "Wireless Mouse",
    "unit_price": "1299.00",   # Arrives as a string from form input
    "quantity": "2",           # Arrives as a string
    "coupon_applied": 1,       # Arrives as an integer flag (1 or 0)
    "discount_rate": 0.10      # Float (10% discount)
}

# 1. TYPE CHECKING: Verify incoming data before processing
if not isinstance(cart_data["unit_price"], (int, float, str)):
    raise ValueError("Invalid price format")

# 2. EXPLICIT TYPE CASTING: Convert strings/flags to usable types
price = float(cart_data["unit_price"])       # str -> float (1299.0)
qty = int(cart_data["quantity"])             # str -> int (2)
has_coupon = bool(cart_data["coupon_applied"]) # int -> bool (True)

# 3. IMPLICIT TYPE CASTING: Python automatically handles int * float
subtotal = price * qty                       # 1299.0 * 2 = 2598.0 (float)

if has_coupon:
    # 'qty' (int) and 'discount_rate' (float) mix safely via implicit casting
    discount = subtotal * cart_data["discount_rate"]
    final_amount = subtotal - discount
else:
    final_amount = subtotal

# 4. EXPLICIT CASTING FOR OUTPUT: Convert numbers back to strings for display
receipt = "Order Summary: " + str(qty) + "x " + cart_data["item"] + " | Total: ₹" + str(round(final_amount, 2))
print(receipt)