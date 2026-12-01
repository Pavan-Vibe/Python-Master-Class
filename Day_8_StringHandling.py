# String handling in Python

# Strings in Python are sequences of characters enclosed in quotes.
# Strings are immutable, meaning they cannot be changed after they are created.
name = "Alice"
greeting = "Hello, " + name + "!"

# String methods
print(greeting.upper())  # Convert to uppercase
print(greeting.lower())  # Convert to lowercase
print(greeting.strip())  # Remove leading and trailing whitespace
print(greeting.replace("Alice", "Bob"))  # Replace a substring

# String formatting
age = 25
message = f"Hello, {name}! You are {age} years old."
print(message)

# Inspection and Indexing
message = "Hi there! Welcome to the Python Master Class."
print(len(message))  # Length of the string
print(message[0])    # First character
print(message[-1])   # Last character

# Cleaning and Normalization
raw_input = "   Hello, World!   "
cleaned_input = raw_input.strip()  # Remove leading and trailing whitespace
print(cleaned_input)  # Output: "Hello, World!"

# Searching and Slicing
print(message.find("Python"))  # Find the index of a substring
print(message[3:10])  # Extract a substring

# Splitting and Joining
words = message.split()  # Split the string into a list of words
print(words)  # Output: ['Hi', 'there!', 'Welcome', 'to', 'the', 'Python', 'Master', 'Class.']
joined_message = " ".join(words)  # Join the list of words back into a string
print(joined_message)  # Output: "Hi there! Welcome to the Python Master Class."

# Validation and Error Handling
user_input = "12345"
if user_input.isdigit():
    print("Valid input: It's a number.")
else:
    print("Invalid input: Not a number.")
    
print(message.find("Python"))  # This line has a typo and will raise an error because 'message' is not defined.
print(message.startswith("Hi"))  # Check if the string starts with a specific substring
print(message.endswith("Class."))  # Check if the string ends with a specific substring
print(message.isalpha())  # Check if the string contains only alphabetic characters