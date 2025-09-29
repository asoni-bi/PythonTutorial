# strings in python are objects

numbers = [11, 22, 33, 44, 55, 66, 77, 11, 22, 22]

numbers.append(88)
print(numbers)

numbers.remove(22)
print(numbers)

length = numbers.__len__()
print(length)
# or
print(len(numbers))

print(numbers.count(22))

numbers.reverse()
print(numbers)

numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)
print("------------------------------------------------")
numbers.insert(3, 90009)
print(numbers)
numbers.insert(-3, 90009)
print(numbers)
print("------------------------------------------------")

numbers.insert(0,  -111)
print(numbers)

print()
print(0000 in numbers)
print(11 in numbers)

count_eleven = numbers.count(11)
print(count_eleven)

print()
# 2D list
votes2 = [["laurie", 10], ["laurie", 10], ["laurie", 10],["Jake", 11], ["Jake", 11]]
laurie_votes = votes2.count(["laurie", 10])
print(laurie_votes)

# no error
sam_votes = votes2.count(["Sam", 10])
print(sam_votes)

print("-------------------SORTING---using sort()---------------------------")
# Checkpoint 1 & 2
addresses = ["221 B Baker St.", "42 Wallaby Way", "12 Grimmauld Place", "742 Evergreen Terrace", "1600 Pennsylvania Ave", "10 Downing St."]
addresses.sort()
print(addresses)
# this will print 'None' as sort() doesn't return any value and addresses.sort() will be assigned a value 'None'
print(addresses.sort())
print("*********************")
# Checkpoint 3
names = ["Ron", "Hermione", "Harry", "Albus", "Sirius"]
names.sort()
print(names)
print("*********************")
# Checkpoint 4 & 5
cities = ["London", "Paris", "Rome", "Los Angeles", "New York"]
sorted_cities = cities.sort()
print(sorted_cities)
print()
cities.sort(reverse=True)
print(cities)
print("-------------------SORTING---using sorted()---------------------------")
games = ["Portal", "Minecraft", "Pacman", "Tetris", "The Sims", "Pokemon"]

# Your code below:
games_sorted = sorted(games)
print(games_sorted)
print()
print(games)
print()
games_sorted_in_reverse = sorted(games, reverse=True)
print(games_sorted_in_reverse)
