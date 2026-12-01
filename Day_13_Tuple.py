# tuple()
# Tuples are used to store multiple items in a single variable.
# They are ordered, immutable, and allow duplicate values.
# Faster and uses less memory
# Fixed data (coordinates, config settings, DB records)

# Standard tuple with mixed data types
employee = ("EMP101", "Aarav Sharma", "Software Engineer", 85000)

# Empty tuple
empty_tuple = ()

# Single-item tuple (MUST include a trailing comma)
single_item = ("Bengaluru",)  # Without the comma, Python treats it as a regular string

# Accessing tuple items (indexing)
print(employee[0])  # Output: EMP101
print(employee[-1])  # Output: 85000 (last item)

# Accessing tuple items (slicing)
print(employee[1:3])  # Output: ('Aarav Sharma', 'Software Engineer') (from index 1 to 2)
print(employee[:2])   # Output: ('EMP101', 'Aarav Sharma') (from start to index 1)

# Immutability of tuples
# Tuples cannot be changed after creation. Attempting to modify an item will raise an error.
# employee[2] = "Senior Software Engineer"  # This will raise a TypeError

# Type casting between lists and tuples
# Converting a tuple to a list
employee_list = list(employee)
print(employee_list)  # Output: ['EMP101', 'Aarav Sharma', 'Software Engineer', 85000]
print(type(employee_list))  # Output: <class 'list'>
# Converting a list back to a tuple
employee_tuple = tuple(employee_list)
print(employee_tuple)  # Output: ('EMP101', 'Aarav Sharma', 'Software Engineer', 85000)