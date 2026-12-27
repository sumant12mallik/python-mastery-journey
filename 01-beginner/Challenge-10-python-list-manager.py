students = ['Sumant', 'Rahul', 'Pintu', 'Gouri']

for name in students:
    print(name)

new_name = input("Enter a new name: ")
students.append(new_name)

students.remove("Sumant")

print("Updated Student List:")

for name in students:
    print(name)

print("Total students:", len(students))
