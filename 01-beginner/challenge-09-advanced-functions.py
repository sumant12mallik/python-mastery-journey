# Task 1: Default Arguments

def student(name="Student", course="Python"):
    print("Name:", name)
    print("Course:", course)

student()
student(name="Sumant", course="HTML")


print("====================")


# Task 2: Keyword Arguments

def student_profile(name, age, city):
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

student_profile(age=26, name="Rahul", city="Mumbai")


print("====================")


# Task 3: Local and Global Scope

count = 10

def show():
    message = "Learning Python"
    print(message)

def update():
    global count
    count = 20

show()
update()

print("Updated count:", count)


print("====================")


# Task 4: Combined Practice

def calculate_total(price, quantity=1):
    return price * quantity

result1 = calculate_total(price=100)
result2 = calculate_total(quantity=5, price=200)

print("Total 1:", result1)
print("Total 2:", result2)
