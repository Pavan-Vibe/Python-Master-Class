# Dictionary{key: value}
# A dictionary in Python is a collection of key-value pairs. 
# Each key is unique and maps to a specific value. 
# Dictionaries are mutable, meaning you can change their content after creation.

# Creating a dictionary
student = {
    "id": "STU123",
    "name": "Aarav Sharma",
    "age": 21,
    "courses": ["Math", "Physics", "Computer Science"]
}

# Access data
# Using [] brackets
print(student["name"])

# Using .get() safely
print(student.get("school", "Nill"))
print(student.get("age"))

# Add and Update data
# Assign a value to a key using =. 
# If the key is new, Python adds it; if it already exists, Python updates it.
student["school"] = "Govt. School"
print(student)
student["age"] = 22
print(student)

# Remove data
# Use .pop() to remove a specific item and capture its value. 
# Or del to delete it directly.
new_sub = student["courses"].pop(0)
print(new_sub)
print(student)
student["courses"].remove("Physics")
print(student)

# Looping
for key, value in student.items():
    print(key, value)