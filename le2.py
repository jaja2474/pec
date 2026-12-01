while True:
	
	print (" ~~ Length Calculator ~~ ")
	print("","-"*26)
	print (" 1. Centimeter to Meter")
	print (" 2. Centimeter to Inches")
	print (" 3. Kilometer to Miles")
	print("","-"*26)
	
	choices = [1, 2, 3]
	userChoice=int(input(f" Enter the number of choice {choices}: "))
	
	if userChoice in choices:
		if userChoice == 1:
			cm=float(input(" Enter centimeter to convert: "))
			print(f" You converted {cm} cm to {cm/100} m.")
		elif userChoice == 2:
			cm=float(input(" Enter centimeter to convert: "))
			print(f" You converted {cm} cm to {cm/2.54} inch.")
		else:
			km=float(input(" Enter kilometer to convert: "))
			print(f" You converted {km} km to {km/1.609} miles: ")
		break
				
	else:
		print(" Invalid choice")
		print(" Select again below")
		print("","-"*26)