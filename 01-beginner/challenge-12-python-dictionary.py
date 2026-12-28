# Challenge 12: Python Dictionary

student = {
    "name": "Sumant",
    "age": 28,
    "course": "Python",
    "city": "Raipur"
}

# Access value using get()
print(student.get("name"))

# Display all keys
print(student.keys())

# Display all values
print(student.values())

# Update dictionary
student.update({"city": "Kolkata"})
print(student)

# Remove age
student.pop("age")
print(student)
