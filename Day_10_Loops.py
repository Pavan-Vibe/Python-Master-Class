# Loops
# Loops in Python let you repeat a block of code automatically instead of writing the same instructions over and over. 
# Python has two primary types of loops: for loops and while loops.

# for loop
# Use a for loop when you have a fixed set of items (like a list, string, or number range) and want to do something with each item.
cart_prices = [499, 1250, 299]  # Prices in ₹
total_bill = 0

for price in cart_prices:
    total_bill = total_bill + price
    print(f"Added ₹{price} | Current Total: ₹{total_bill}")

print(f"Final Checkout Amount: ₹{total_bill}")

# while loop
# Use a while loop when you do not know ahead of time how many repetitions you need, so the loop runs as long as a specific condition stays True.
correct_pin = "4821"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    entered_pin = input("Enter your 4-digit PIN: ")
    attempts += 1  # Update counter to avoid an infinite loop
    
    if entered_pin == correct_pin:
        print("PIN accepted! Access granted.")
        break  # Immediately exits the loop
    else:
        print(f"Wrong PIN. Attempts left: {max_attempts - attempts}")

# loop control statements:

# break - Immediately exits the loop
countdown = 5
while countdown > 0:
    print(countdown)
    countdown -= 1
    if countdown == 0:
        print("Breaking the loop at 0!")
        break  # Exit the loop when countdown reaches 0
    
# continue - Skips the rest of the code in the current iteration and moves to the next iteration
numbers = [1, -2, 3, -4, 5]
for num in numbers:
    if num < 0:
        print(f"Skipping negative number: {num}")
        continue  # Skip negative numbers
    print(f"Processing positive number: {num}")
    
# pass - Does nothing; acts as a placeholder for future code
for i in range(3):
    if i == 1:
        pass  # Placeholder for future logic
    print(f"Current iteration: {i}")