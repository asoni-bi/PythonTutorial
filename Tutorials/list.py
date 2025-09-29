import random

cities = ["London", "Bangalore", "New York", "Singapore", "Auckland", "Milan"]

# lists all items in the list
print(cities[::])
print(cities[:])   # gives the same output

# lists all items in reverse
print(cities[::-1])

print()
print(cities[2])
print(cities[-2])

cities[4] = "Christchurch"
print(cities)

print(cities[2:5])
print(cities)


print("***********************************************")
# ••••••••••list slicing••••• - to access London to Singapore
print(cities[0:4])
# list slicing - to access Bangalore to Milan
print(cities[1:6])

# experiments
print(cities[1:20])
print(cities[2:(len(cities))])

# print a random element
print(cities[(random.randint(0, (len(cities) - 1)))])

print(cities[0:(random.randint(0, (len(cities))))])


# print first 2 elements
print(cities[:2])
# print all elements except first 2
print(cities[2:])

# print last 2 elements
print(cities[-2:])

# print all elements except last 2
print(cities[:-2])

