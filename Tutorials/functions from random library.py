import random
from decimal import Decimal

# Generate a random number between 0.0 and 1.0
print(random.random())

# Generate a random integer between 4 and 10
print(random.randint(4, 10))

# Select a random element from a list
my_list = [1, 2, 3, 4, 5]
print(random.choice(my_list))

# Shuffle a list
random.shuffle(my_list)
print(my_list)

# Sample elements from a list
print(random.sample(my_list, 3))