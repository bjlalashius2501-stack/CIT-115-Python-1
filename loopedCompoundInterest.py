# LOOPING COMPOUND INTEREST CODING ASSIGNMENT
# BRANDON LALASHIUS | 11/16/2025


# After my attempts at using a 'while not' loop to check if the value
# is negative, a string, or a float (besides for the interest rate),
# i caved and used the below loops including the try except loop (had to google to find the ValueError TypeError exception)
#
# my initial loop attempts were:
# while not intDeposit < or not intDeposit == int(intDeposit)
# this didn't quite work, all things considered
#
#
# f"{floatMonthlyNewBal:,.2f}" == USED TO FORMAT THE NUMBER TO INCLUDE COMMAS WHEN NEEDED, AND ROUND TO 2 DECIMAL PLACES
# USED FOR CURRENCY
#
#
#IF I COULD, I WOULD USE A DEF INSTEAD:
# def currencyConvert(num):
# 	newNum = f"{"$"}{num:,.2f}"
# 	return newNum
#
# convertedAmount = currencyConvert(120362.42)
# print(convertedAmount)
#
#
# OUTPUT == $120,362.44
#
#
# PLEASE NOTE THAT THE ENDING LINE OF input("PRESS ENTER TO EXIT") IS TO KNOW THE PROGRAM 100% RAN,
# AND THAT IT IS SAFE TO FULLY CLOSE THE PROGRAM (i use sublime text as my editor, and the built-in termial doesn't like inputs,
# so i have to open the program with python (not idle) and work in there)


while True:
	intDeposit = input("What is the Original Deposit (positive value) => ") # initial input
	try:
		intNum = int(intDeposit)	# if the input IS an integer, continue
		if intNum > 0:				# if the input is GREATER than 0
			break					# break out of the loop
		else:
			print("Input must be a positive numeric value")
	except ValueError:
		print("Input must be a positive numeric value")
# ALL THE ABOVE else & exception ARE JUST TO HANDLE ANY ERRORS THAT MAY OCCUR




# the above is true for all others (except the interest rate is a float, and not an integer)
while True:
	floatInterestRate = input("What is the Interest Rate (positive value) => ")
	try:
		floatNum = float(floatInterestRate)
		if floatNum > 0:
			break
		else:
			print("Input must be a positive numeric value")
	except ValueError:
		print("Input must be a positive numeric value")


while True:
	intMonthAmount = input("What is the Number of Months (positive value) => ")
	try:
		intNum = int(intMonthAmount)
		if intNum > 0:
			break
		else:
			print("Input must be a positive numeric value")
	except ValueError:
		print("Input must be a positive numeric value")


while True:
	intGoal = input("What is the Goal Amount (can enter 0 but not negative) => ")
	try:
		intNum = int(intGoal)
		if intNum >= 0:
			break
		else:
			print("Input must be 0 or greater")
	except ValueError:
		print("Input must be 0 or greater")




## CONVERSIONS & CALCULATIONS
## CONVERT THE INTEREST RATE INTO A DECIMAL
## THEN CONVERT IT INTO THE MONTHLY INTEREST RATE



floatMonthlyNewBal = float(intDeposit)	# the deposit, as something that can be manipulated
floatDecimalRate = float(floatInterestRate) / 100	# the conversion for the decimal rate
floatMonthlyIntRate = floatDecimalRate / 12		# the monthly rate conversion


## iterate through for the number of months that was inputted
## multiply the initial deposit by the monthly rate
## add the calculated monthly interest back to the deposit
## print the output to the terminal

for i in range(int(intMonthAmount)):
	floatInterestForMonth = floatMonthlyNewBal * floatMonthlyIntRate
	floatMonthlyNewBal += floatInterestForMonth
	print("Month ", i + 1, " Account Balance is:", f"{'$'}{floatMonthlyNewBal:,.2f}")



intIterations = 0
floatNewAccountBalance = float(intDeposit)

## once the deposit + monthly interest is outputted, move onto the goal calculations
## using the while loop, keep record of the loop iterations, and run the same
## code as above, but add an if statement that checks if the new balance is
## equal to or greater than the goal, and print the amount of months it takes

while True:
	intIterations += 1	# THIS IS THE AMOUNT OF TIMES THIS LOOP ITERATES THROUGH

	floatInterestForMonth = floatNewAccountBalance * floatMonthlyIntRate
	floatNewAccountBalance += floatInterestForMonth

	if floatNewAccountBalance >= int(intGoal):
		print("It will take:", intIterations, " months to reach the goal of $", str(intGoal))
		break



# handle any attempts to close a windows terminal immediately after completion
# this way the user can view any outputs as needed, without the programming shutting down

input("PRESS ENTER TO EXIT")
