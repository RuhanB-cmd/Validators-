correct_user = "Ruhan"
correct_pass = "password"

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == correct_user and password == correct_pass:
	print("Access granted")
else:
	print("Invalid login")