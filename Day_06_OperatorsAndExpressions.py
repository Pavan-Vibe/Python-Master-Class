# Operators and Expressions

# Operators are special symbols that perform operations on variables and values. 
# For example, the + operator adds two numbers, while the * operator multiplies them.

# Expressions are combinations of variables, values, and operators that are evaluated to produce a new value.
# For example, the expression 2 + 3 evaluates to 5.

# 'price' and '0.18' are operands; '*' is the operator
price = 500
gst = price * 0.18  # 'price * 0.18' is the expression (evaluates to 90.0)

# Arithmetic Operators
# These operators are used to perform mathematical operations.
a = 10
b = 5
add = a + b     # Addition
sub = a - b     # Subtraction
mul = a * b     # Multiplication
div = a / b     # Division
fdiv = a // b   # Floor Division
mod = a % b     # Modulus
exp = a ** b    # Exponentiation

# Comparison Operators
# These operators compare two values and return a boolean result (True or False).
c = 10
d = 5
eq = c == d     # Equal to
ne = c != d     # Not equal to
lt = c < d      # Less than
le = c <= d     # Less than or equal to
gt = c > d      # Greater than
ge = c >= d     # Greater than or equal to

# Logical Operators
# These operators are used to combine conditional statements.
is_student = True
is_employee = False
and_op = is_student and is_employee  # Logical AND
or_op = is_student or is_employee    # Logical OR
not_op = not is_student    # Logical NOT

# Assignment Operators
# These operators are used to assign values to variables.
x = 10
x += 5   # Equivalent to x = x + 5  
x -= 3   # Equivalent to x = x - 3
x *= 2   # Equivalent to x = x * 2
x /= 4   # Equivalent to x = x / 4
x %= 3   # Equivalent to x = x % 3
x **= 2  # Equivalent to x = x ** 2

# Membership Operators
# These operators are used to test if a value is present in a sequence (like a list, tuple, or string).
list_items = [1, 2, 3, 4, 5]
in_op = 3 in list_items      # True, because 3 is in the list
not_in_op = 6 not in list_items  # True, because 6 is not in the list

# Identity Operators
# These operators are used to compare the memory locations of two objects.
name1 = "Alice"
name2 = "Alice"
is_op = name1 is name2       # True, because both refer to the same object
is_not_op = name1 is not name2  # False, because both refer to the same object

# Bitwise Operators
# These operators are used to perform bit-level operations on integers.
p = 5  # In binary: 0101
q = 3  # In binary: 0011
and_bitwise = p & q  # Bitwise AND: 0101 & 0011 = 0001 (1)
or_bitwise = p | q   # Bitwise OR: 0101 | 0011 = 0111 (7)
xor_bitwise = p ^ q  # Bitwise XOR: 0101 ^ 0011 = 0110 (6)

# Building a Real-Time Combined Expression
cart_total = 650
coupon = 100
is_prime = True

# Complex expression combining arithmetic, comparison, and logical operators
gets_free_delivery = ((cart_total - coupon) >= 500) and is_prime

print("Free Delivery Eligible:", gets_free_delivery)
