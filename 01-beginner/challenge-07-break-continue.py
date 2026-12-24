number = int(input("Please enter a number: "))

for i in range(1, number + 1):
    if i == 5:
        continue

    if i == 8:
        break

    print(i)
