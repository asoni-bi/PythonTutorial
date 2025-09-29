
# Program to take weight input from user in lbs and calculate the cheapest shipping option

weight_of_package = float(input("Enter the weight of the package in lbs: "))
#weight_of_package = 6
ground_shipping_cost = 0
ground_shipping_premium_cost = 125
drone_sipping_cost = 0

if weight_of_package <= 2:
    ground_shipping_cost = (weight_of_package * 1.50) + 20
    drone_sipping_cost = (weight_of_package * 4.50)
elif (weight_of_package > 2) and (weight_of_package <= 6):
    ground_shipping_cost = (weight_of_package * 3.00) + 20
    drone_sipping_cost = (weight_of_package * 9.00)
elif (weight_of_package > 6) and (weight_of_package <= 10):
    ground_shipping_cost = (weight_of_package * 4.00) + 20
    drone_sipping_cost = (weight_of_package * 12.00)
else:
    ground_shipping_cost = (weight_of_package * 4.75) + 20
    drone_sipping_cost = (weight_of_package * 14.25)

print("Ground Shipping: " + str(ground_shipping_cost))
print("Drone Shipping: " + str(drone_sipping_cost))
print("Ground Shipping Premium: " + str(ground_shipping_premium_cost))

if (ground_shipping_cost < drone_sipping_cost) and (ground_shipping_cost < ground_shipping_premium_cost):
    print("Best shipping option: " + "Ground Shipping")
    print("Cost: " + str(ground_shipping_cost))
elif (drone_sipping_cost < ground_shipping_cost) and (drone_sipping_cost < ground_shipping_premium_cost):
    print("Best shipping option: " + "Drone Shipping")
    print("Cost: " + str(drone_sipping_cost))
elif (ground_shipping_premium_cost < ground_shipping_cost) and (ground_shipping_premium_cost < drone_sipping_cost):
    print("Best shipping option: " + "Ground Shipping Premium")
    print("Cost: " + str(ground_shipping_premium_cost))
else:
    print("Multiple options")
