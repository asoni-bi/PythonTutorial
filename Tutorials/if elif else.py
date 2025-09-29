
# weight conversion program

weight = float(input("Enter your weight "))
weight_unit = input("Enter the weight unit ")

if weight_unit.lower() == 'k':
    weight_in_lbs = weight * 2.2  # indentation to represent block of code
    print("Weight in Lbs is " + str(weight_in_lbs))

elif weight_unit.lower() == 'l':
    weight_in_kgs = weight / 2.2
    print("Weight in Kgs is " + str(weight_in_kgs))

else:
    print("Invalid input")
