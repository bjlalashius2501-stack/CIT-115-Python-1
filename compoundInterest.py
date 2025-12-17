# COMPOUND INTEREST CODING ASSIGNMENT
# BRANDON LALASHIUS | 10/6/2025



# THE COMMENTED OUT CODE BELOW WAS STRICTLY USED TO TEST IF THE FORMULA WAS SET UP PROPERLY
# TEST_PV = 1000
# TEST_R = 2.5
# TEST_T = 2
# TEST_M = 12
# test_FV = 0
# testCalc_R = TEST_R / 100
# test_FV = TEST_PV * (1 + (testCalc_R / TEST_M)) ** (TEST_M * TEST_T)



# This is where the fun begins!
# all values below (floats & ints) are straight inputs
pv = input("Enter the starting principle: ")
baseR = input("Enter the annual interest rate: ")	# r is called baseR before being divided by 100
m = input("How many times per year is the interest compound? : ")
t = input("For how many years will the account earn interest? : ")

fv = 0 # the output is being set to 0 beforehand (python prefers this to be set like this)

r = float(baseR) / 100 # r is now divided by 100

# the actual formula, all inputted numbers are read as floats
fv = float(pv) * (1 + (float(r) / float(m))) ** (float(m) * float(t))

roundedFV = round(fv, 2)	# rounding FV to 2 decimal places
formattedFV = format(roundedFV, ",")	# formatting the number to include commas
print("At the end of " + str(m) + " years you will have $" + str(formattedFV))

# JUST AN EASIER WAY TO BE 1000% SURE THE PROGRAM WORKED, AND DOESN'T JUST CLOSE WHEN DONE
input("PRESS ENTER TO EXIT PROGRAM")
