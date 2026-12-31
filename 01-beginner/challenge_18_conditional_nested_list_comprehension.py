
# Python Mastery Journey
# Challenge 18: Conditional & Nested List Comprehension

# Task 1: Even and Odd
numbers = [12, 7, 18, 5, 20, 9, 14, 3, 16, 11]
result = ["Even" if num % 2 == 0 else "Odd" for num in numbers]
print("Even/Odd:", result)

# Task 2: Pass and Fail
marks = [95, 32, 76, 28, 65, 39, 88, 45, 20, 55]
results = ["Pass" if num >= 40 else "Fail" for num in marks]
print("Results:", results)

# Task 3: Nested List Comprehension
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
all_numbers = [num for row in matrix for num in row]
even_numbers = [num for row in matrix for num in row if num % 2 == 0]
print("All Numbers:", all_numbers)
print("Even Numbers:", even_numbers)

# Task 4: Conditional Labels
numbers = [10, 15, 20, 25, 30, 35, 40, 45, 50]
result = ["Pass" if num >= 20 else "Fail" for num in numbers]
print("Conditional Labels:", result)

# Task 5: Discount Calculation
prices = [100, 250, 500, 750, 1000, 1500, 2000]
discounted_prices = [
    num * 0.90 if num >= 500 else num * 0.95
    for num in prices
]
print("Discounted Prices:", discounted_prices)
