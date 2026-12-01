# set{}
# A set is an unordered collection of unique items. 
# Sets are useful when you want to store a collection of items without duplicates 
# And perform operations like union, intersection, and difference.

# Creating a set

fruits = {"apple", "banana", "cherry"}
information = set(["name", "Aarav", "age", 30, "city", "Bengaluru"])  # Using the set() constructor

# Adding items to a set
fruits.add("date")  # Adds 'date' to the set
fruits.update(["elderberry", "fig"])  # Adds multiple items to the set

# Removing items from a set
fruits.remove("banana")  # Removes 'banana' from the set (raises KeyError if not found)
fruits.discard("grape")  # Removes 'grape' if it exists; does nothing if it doesn't exist

# Set operations:

numbers = {1, 2, 3, 4, 5}
even = {2, 4, 6, 8}

# Union: Combines two sets, removing duplicates
all_numbers = numbers.union(even)  # or numbers | even
print(f"All Numbers: {all_numbers}")  # Output: {1, 2, 3, 4, 5, 6, 8}

# Intersection: Returns items that are present in both sets
common_numbers = numbers.intersection(even)  # or numbers & even
print(f"Common Numbers: {common_numbers}")  # Output: {2, 4}

# Difference: Returns items that are in the first set but not in the second set
unique_numbers = numbers.difference(even)  # or numbers - even
print(f"Unique Numbers: {unique_numbers}")  # Output: {1, 3, 5}

# Symmetric Difference: Returns items that are in either set, but not in both
symmetric_diff = numbers.symmetric_difference(even)  # or numbers ^ even
print(f"Symmetric Difference: {symmetric_diff}")  # Output: {1, 3, 5, 6, 8}

# Real-Time Example (E-Commerce Store)

# Customer emails from two campaigns (with accidental duplicates)
diwali_buyers = {"amit@mail.com", "priya@mail.com", "rahul@mail.com", "amit@mail.com"}
new_year_buyers = {"priya@mail.com", "sneha@mail.com", "vikram@mail.com"}

# 1. Remove duplicates automatically
print("Unique Diwali Buyers:", diwali_buyers)

# 2. Find loyal customers who bought in BOTH sales (Intersection)
loyal_customers = diwali_buyers & new_year_buyers
print("Loyal Customers:", loyal_customers)
# Output: {'priya@mail.com'}

# 3. Create a master email list without duplicates (Union)
all_customers = diwali_buyers | new_year_buyers
print("Total Unique Customers:", len(all_customers))
# Output: 5

# 4. Find customers who bought during Diwali, but missed the New Year sale (Difference)
retarget_list = diwali_buyers - new_year_buyers
print("Send New Year Reminder To:", retarget_list)
# Output: {'amit@mail.com', 'rahul@mail.com'}