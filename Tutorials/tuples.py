# tuples are like lists, but they are immutable; can't be changed;
# values are passed within parentheses instead of square brackets
# used when you don't want someone to accidentally alter the values

numbers = (4, 88, 38, 67, 42, 38)

print(numbers)
print(numbers[2])

# numbers[2] = 99   -> error, tuples don't support assignment

print(numbers.count(38))
print(numbers.__len__())

nos = (0, 11, 11, 111)
print(numbers.__add__(nos))




