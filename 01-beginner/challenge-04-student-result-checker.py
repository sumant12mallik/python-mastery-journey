
name = input("Enter your name: ")
mark = int(input("Enter your marks: "))

print(f"Hello {name}")

if mark >= 90:
    print("You passed with Grade A")

elif mark >= 60:
    print("You passed with Grade B")

elif mark >= 40:
    print("You passed with Grade C")

else:
    print("You are Fail")
  
