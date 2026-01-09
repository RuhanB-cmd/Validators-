name = input("Enter your name: ")

g1 = float(input("Enter grade for class 1: "))
g2 = float(input("Enter grade for class 2: "))
g3 = float(input("Enter grade for class 3: "))
g4 = float(input("Enter grade for class 4: "))
g5 = float(input("Enter grade for class 5: "))

average = (g1 + g2 + g3 + g4 + g5) / 5

extra_credit = 0

attendance = input("Did you attend more than 90% of classes? (yes/no): ").lower()
if attendance == 'yes':
	extra_credit += 2

extracurricular = input("Did you participate in extracurricular activities? (yes/no): ").lower()
if extracurricular == 'yes':
	extra_credit += 2

final_avg = average + extra_credit

print(f"{name}, your final average is: {final_avg}")
