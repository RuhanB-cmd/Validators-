before_discount = float(input("Enter the total amount before discount: "))

if before_discount >= 6000:
	discount = 0.10
elif before_discount >= 2000:
	discount = 0.05
else:
	discount = 0.0

after_discount = before_discount * (1 - discount)

print("Discount applied:", discount * 100, "%")
print("Total amount after discount:", after_discount)