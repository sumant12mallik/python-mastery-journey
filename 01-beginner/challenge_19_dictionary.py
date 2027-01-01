
# Python Mastery Journey
# Challenge 19: Dictionary Operations

# Task 1: Create and access dictionary
student = {
    "name": "Rahul",
    "age": 25,
    "course": "Python",
    "city": "Mumbai",
    "marks": 85
}

print(student)
print(student["name"])
print(student["marks"])

# Task 2: Add, Update and Delete
employee = {
    "name": "Amit",
    "age": 26,
    "salary": 25000,
    "department": "IT"
}

employee["email"] = "amit@gmail.com"
employee["salary"] = 35000
employee["department"] = "Data Analytics"
del employee["age"]

print(employee)

# Task 3: Dictionary Methods
student = {
    "name": "Rahul",
    "age": 25,
    "course": "Python",
    "marks": 85
}

print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))
print(student.get("marks"))
print(student.get("city"))

# Task 4: Loop Through Dictionary
employee = {
    "name": "Amit",
    "salary": 35000,
    "department": "IT",
    "experience": 3,
    "city": "Mumbai"
}

for key, value in employee.items():
    print(key, ":", value)

for key, value in employee.items():
    if key == "salary" or key == "experience":
        print(key, ":", value)

# Task 5: List of Dictionaries
students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Aman", "marks": 35},
    {"name": "Priya", "marks": 92},
    {"name": "Rohit", "marks": 28},
    {"name": "Neha", "marks": 75}
]

# Display all students
for student in students:
    print(student["name"], ":", student["marks"])

# Display passing students
print("Passing Students:")

for student in students:
    if student["marks"] >= 40:
        print(student["name"], ":", student["marks"])

# Display Pass/Fail result
for student in students:
    if student["marks"] >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print(student["name"], ":", result)
  
