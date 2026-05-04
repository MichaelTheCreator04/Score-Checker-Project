def calculate_grade(score):
	if score>=70 and score<=100:
		return "A"
	elif score>=60:
		return "B"
	elif score>=50:
		return "C"
	elif score>=40:
		return "D"
	elif score<40:
		return "F"
	else:
		print("Invalid Score.")
		