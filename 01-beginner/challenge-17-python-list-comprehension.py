
# Python Challenge 17
# Topic: List Comprehension

# Task 1: Create a list from 1 to 10
numbers = [i for i in range(1, 11)]
print("Numbers:", numbers)

# Task 2: Calculate squares
squares = [i**2 for i in range(1, 11)]
print("Squares:", squares)

# Task 3: Extract even numbers
even_numbers = [i for i in range(1, 11) if i % 2 == 0]
print("Even Numbers:", even_numbers)

# Task 4: Squares of numbers divisible by 3
divisible_squares = [
    i**2 for i in range(1, 21) if i % 3 == 0
]
print("Divisible by 3 Squares:", divisible_squares)

# Task 5: Student marks and bonus
marks = [35, 78, 90, 42, 29, 65, 88, 30, 95, 50]

passing_marks = [num for num in marks if num >= 40]
bonus_marks = [num * 1.10 for num in marks if num >= 40]

print("Passing Marks:", passing_marks)
print("Bonus Marks:", bonus_marks)
