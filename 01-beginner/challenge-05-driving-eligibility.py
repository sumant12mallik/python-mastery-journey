name = input("entar your name : ")
age = int(input("entar your age : "))
licence = input("do you have driving licemce say 'yes/no : '")
print(f"hello {name}")
if age >= 18 :
	if licence == 'yes' :
		print("Eligible to Drive ")
	else :
		print("Driving License Required")
else :
	print("Age requirement not met ")
