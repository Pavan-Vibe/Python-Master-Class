# Conditional Statements in Python


# Conditional statements allow you to execute different blocks of code based on certain conditions.

# if statement
# The if statement evaluates a condition and executes a block of code if the condition is True.
pin_entered = 1234
correct_pin = 1234

if pin_entered == correct_pin:
    print("PIN accepted. Welcome!")
    
# if-else statement
# The if-else statement allows you to execute one block of code if the condition is True, and another block of code if the condition is False.
account_balance = 5000
withdraw_amount = 7000

if withdraw_amount <= account_balance:
    print("Dispensing cash...")
else:
    print("Insufficient balance!")
    
# if-elif-else statement
# The if-elif-else statement allows you to check multiple conditions.
withdraw_amount = 25000

if withdraw_amount <= 0:
    print("Invalid amount. Enter more than ₹0.")
elif withdraw_amount > 20000:
    print("Limit exceeded. Max withdrawal is ₹20,000 per transaction.")
else:
    print("Transaction approved!")

# Nested if statements
# You can also nest if statements within each other to check multiple conditions.
card_inserted = True
pin_correct = True
account_balance = 10000
withdraw_amount = 2000

if card_inserted:
    if pin_correct:
        if withdraw_amount <= account_balance:
            account_balance -= withdraw_amount
            print(f"Success! Remaining balance: ₹{account_balance}")
        else:
            print("Insufficient funds.")
    else:
        print("Incorrect PIN.")
else:
    print("Please insert your card.")
