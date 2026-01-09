num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == '+':
	print("result:", num1 + num2)
elif operator == '-':
	print("result:", num1 - num2)
elif operator == '*':
	print("result:", num1 * num2)
elif operator == '/':
	if num2 != 0:
		print("result:", num1 / num2)
	else:
		print("Not possible to divide by zero")
else:
	print("Invalid operator")