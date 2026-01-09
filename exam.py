attendance = float(input("Enter your attendance percentage: "))
score = float(input("Enter your exam score: "))

if attendance >= 75 and score >= 40:
	print("Eligible for next level.")
else:
	print("Not eligible.")