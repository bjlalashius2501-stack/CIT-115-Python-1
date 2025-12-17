###### Inter-Planatary Weight Conversion
###### CODE BY: BRANDON LALASHIUS


### NAMED SURFACE GRAVITY FACTOR CONSTANTS ###
f_MercuryGravityFactor = 0.38
f_VenusGravityFactor = 0.91
f_MoonGravityFactor = 0.165
f_MarsGravityFactor = 0.38
f_JupiterGravityFactor = 2.34
f_SaturnGravityFactor = 0.93
f_UranusGravityFactor = 0.92
f_NeptuneGravityFactor = 1.12
f_PlutoGravityFactor = 0.066	# MAKE PLUTO A PLANET AGAIN!



# ALL CALCULATED WEIGHTS HAVE TO START AT 0, OTHERWISE PYTHON BREAKS DOWN! #
f_CalculateMercuryWeight = 0
f_CalculateVenusWeight = 0
f_CalculateMoonWeight = 0
f_CalculateMarsWeight = 0
f_CalculateJupiterWeight = 0
f_CalculateSaturnWeight = 0
f_CalculateUranusWeight = 0
f_CalculateNeptuneWeight = 0
f_CalculatePlutoWeight = 0




s_nameInput = input("Hello, Please Input Your Name => ")
f_weightInput = input("Hello, Please Input Your Weight (lbs / pounds) => ")



### MATH TIME ###
# * You have to take the value of the weight input as a float, then using the other floats * #
# * Calculate out the various weights for each planet * #

# In order to round the numbers to 2 decimal places, the round function is used
# round(number, places)
# example is to round 3.25685 to 2 places by doing == round(3.25685, 2)

# in this case, the calculated weight is done by making sure the weights are a float
# then multiplying them together, and round the answer to 2 decimal places all on a single
# line of code

f_CalculateMercuryWeight = round((float(f_weightInput) * float(f_MercuryGravityFactor)), 2)
f_CalculateVenusWeight = round((float(f_weightInput) * float(f_VenusGravityFactor)), 2)
f_CalculateMoonWeight = round((float(f_weightInput) * float(f_MoonGravityFactor)), 2)
f_CalculateMarsWeight = round((float(f_weightInput) * float(f_MarsGravityFactor)), 2)
f_CalculateJupiterWeight = round((float(f_weightInput) * float(f_JupiterGravityFactor)), 2)
f_CalculateSaturnWeight = round((float(f_weightInput) * float(f_SaturnGravityFactor)), 2)
f_CalculateUranusWeight = round((float(f_weightInput) * float(f_UranusGravityFactor)), 2)
f_CalculateNeptuneWeight = round((float(f_weightInput) * float(f_NeptuneGravityFactor)), 2)
f_CalculatePlutoWeight = round((float(f_weightInput) * float(f_PlutoGravityFactor)), 2)

print("")
print("Hello, " + s_nameInput + ", here are your weights on the various planets in our Solar System:")

# ALL NUMBERS HAVE TO BE CONVERTED TO A STRING FIRST! THATS WHY str(number) IS USED
print("Your Weight on Earth: 				" + str(f_weightInput))
print("Your Weight on Mercury: 			" + str(f_CalculateMercuryWeight))
print("Your Weight on Earth's Moon: 			" + str(f_CalculateMoonWeight))
print("Your Weight on Mars: 				" + str(f_CalculateMarsWeight))
print("Your Weight on Jupiter: 			" + str(f_CalculateJupiterWeight))
print("Your Weight on Saturn: 				" + str(f_CalculateSaturnWeight))
print("Your Weight on Uranus: 				" + str(f_CalculateUranusWeight))
print("Your Weight on Neptune: 			" + str(f_CalculateNeptuneWeight))
print("Your Weight on Pluto: 				" + str(f_CalculatePlutoWeight))

print("")
input("PRESS ENTER TO EXIT THE PROGRAM")
