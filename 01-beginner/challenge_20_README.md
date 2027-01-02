
# Python Mastery Journey
# Challenge 20: Tuples in Python

# Task 1: Create and Access Tuple
names = ('Sumant', 'Suresh', 'Ramesh', 'Rohit', 'Sukant')

print("Complete Tuple:", names)
print("First Student:", names[0])
print("Last Student:", names[-1])
print("Total Students:", len(names))

# Task 2: Tuple Methods and Functions
numbers = (10, 20, 30, 40, 50, 20, 30)

print("Count of 20:", numbers.count(20))
print("Index of 40:", numbers.index(40))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# Task 3: Tuple Slicing
data = (5, 10, 15, 20, 25, 30, 35, 40)

print("First 4 Elements:", data[:4])
print("Last 3 Elements:", data[-3:])
print("Every Second Element:", data[::2])

# Task 4: Tuple Unpacking
student = ("Rahul", 25, "Python", 85)

name, age, course, marks = student

print("Name:", name)
print("Age:", age)
print("Course:", course)
print("Marks:", marks)

# Task 5: Tuple Loop and Conditions
numbers = (12, 7, 18, 5, 20, 9, 14, 3)

print("All Numbers:")
for num in numbers:
    print(num, end=" ")

print("\nEven Numbers:")
for num in numbers:
    if num % 2 == 0:
        print(num, end=" ")

total = sum(numbers)
print("\nSum of All Numbers:", total)
