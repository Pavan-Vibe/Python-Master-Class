"""
Variables:
A variable is a named location in memory that stores a value.
In Python, you don't need to declare the type of a variable when you create it.
"""

score = 100         # This is an integer variable
player = "Pavan"    # This is a string variable

print(score)         # Output: 100
print(player)        # Output: Pavan

# You can also change the value of a variable after it has been created

score = 150         # Now the score variable holds a new integer value
player = "Alice"    # Now the player variable holds a new string value

print(score)         # Output: 150
print(player)        # Output: Alice

# Real-World Example: Updating Variables

# Variables are called "variables" because their values can vary (change) while a program runs. 
# For example, tracking a game score:

score = 0             # Game starts at 0
print(score)          # Output: 0

score = score + 10    # Player scores 10 points
print(score)          # Output: 10