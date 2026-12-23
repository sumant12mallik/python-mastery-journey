number = int(input("please enter a number : "))
for i in range(1,number+1):
	print(i)
print("====================")
i = 1
j = 0
while i <= number :
	print(i)
	j += i
	i += 1
print("====================")
print(j)
