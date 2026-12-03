# Python Dictionaries

student = {
    "name": "Kavi",
    "age": 18,
    "course": "Artificial Intelligence",
    "marks": 90
}

# Display dictionary
print("Student Details:", student)

# Access values
print("Name:", student["name"])
print("Age:", student["age"])

# Add a new item
student["city"] = "Tamil Nadu"
print("After Adding:", student)

# Update a value
student["marks"] = 95
print("Updated Marks:", student["marks"])

# Display all keys
print("Keys:", student.keys())

# Display all values
print("Values:", student.values())
