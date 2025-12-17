## BRANDON LALASHIUS ##
## LISTS AND REAL ESTATE ANALYZER CODE CHALLENGE ##




## The getFloatInput was pretty straight forward, using similar loop code as what was used in
## the looping compound interest code challenge

def getFloatInput(string):
	while True:
		strValue = input(string)
		try:
			fValue = float(strValue)
			if fValue > 0:
				break
			else:
				print("Input must be a positive numeric value")

		except ValueError:
			print("Input must be a positive numeric value")


	return fValue
	

## Quite some time was used to figure out how to calculate out the median
## Can't belive i forgot briefly how to use the // operator!

def getMedian(lCondition):
	iListLength = len(lCondition)
	iMid = iListLength // 2

	if iListLength % 2 == 0:
		fMedian = (lCondition[iMid - 1] + lCondition[iMid]) / 2
	else:
		fMedian = lCondition[iMid]


	return fMedian



## This loop had some issues initially
## After lots of trial and error, finally the main while loop worked
## Turns out, i just broke out of the loop when you inputted 'y' instead of n

def main():
	salesList = []

	while True:
		fSalePrice = getFloatInput("Enter Property Sales Value => ")
		try:	
			salesList.append(fSalePrice)
			continueSelector = input("Enter Another Value? Y or N => ")

			if continueSelector.lower() == "n":
				break

		except ValueError as e:
			print("Value Error: ", e)



	salesList.sort()

	iPropertyCounter = 1
	for price in salesList:
		print(f"Property {iPropertyCounter}: ${price:,.2f}")	## Formatting also used in compound interest
		iPropertyCounter += 1


	fMin = min(salesList)
	fMax = max(salesList)
	fTotal = sum(salesList)
	fAverage = sum(salesList) / len(salesList)
	fFinalMedian = getMedian(salesList)
	fCommission = sum(salesList) * 0.03


	print(f"Minimum: ${fMin:,.2f}")
	print(f"Maximum: ${fMax:,.2f}")
	print(f"Total: ${fTotal:,.2f}")
	print(f"Average: ${fAverage:,.2f}")
	print(f"Median: ${fFinalMedian:,.2f}")
	print(f"Commission: ${fCommission:,.2f}")




main()	## gotta run the main function!



## Just for a raw command line interface to allow user to read outputs
input("PRESS ENTER TO EXIT")
