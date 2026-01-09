def ask_about_day():
	name = input("What is your name? ")
	reply = input(f"Hi {name}, how has your day been? (positive/negative) ")
	if reply == "positive":
		print("Lovely to hear!")
	elif reply == "negative":
		print("Sorry to hear that.")
	else:
		print("Could you be more clear?")

ask_about_day()