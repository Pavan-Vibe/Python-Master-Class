# list[]
# Lists are used to store multiple items in a single variable. 
# They are ordered, mutable,mixed data types and allow duplicate values.
my_list = ["apple", "banana", "cherry"]
print(my_list)
print(type(my_list))  # Output: <class 'list'>

# list methods

# Adding:
# append()
# insert()
# extend()

# Removing:
# remove()
# pop()
# clear()

# Searching and counting:
# index()
# count()

# Ordering and copying:
# sort()
# reverse()
# copy()

# Accessing list items (indexing)
print(my_list[0])  # Output: apple
print(my_list[-1])  # Output: cherry (last item)

# Modifying list items
my_list[1] = "blueberry"  # Change banana to blueberry
print(my_list)  # Output: ['apple', 'blueberry', 'cherry']

# Adding items to a list
my_list.append("date")  # Adds 'date' to the end of the list
print(my_list)  # Output: ['apple', 'blueberry', 'cherry', 'date']

# Removing items from a list
my_list.remove("cherry") # Removes 'cherry' from the list
print(my_list)  # Output: ['apple', 'blueberry', 'date']
my_list.pop()  # Removes the last item ('date') from the list
print(my_list)  # Output: ['apple', 'blueberry']

# List slicing
# Slicing allows you to access a range of items in a list.
my_list = ["apple", "banana", "cherry", "date", "fig"]
print(my_list[1:4])  # Output: ['banana', 'cherry', 'date'] (from index 1 to 3)
print(my_list[:3])   # Output: ['apple', 'banana', 'cherry'] (from start to index 2)
print(my_list[2:])   # Output: ['cherry', 'date', 'fig'] (from index 2 to end)

# List Looping
# You can loop through a list using a for loop.
for fruit in my_list:
    print(fruit)  # Prints each fruit in the list