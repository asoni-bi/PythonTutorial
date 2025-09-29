# range has the actual numbers, it does not refer to index
# if only 1 value is passed, the range starts from 0 and ends at the passed value

numbers = range(6)
print(numbers)
for number in numbers:
    print(number)

print("------------")

numbers = range(1, 6)
print(numbers)
for number in numbers:
    print(number)

print("------------")

numbers = range(5, 10)
print(numbers)
for number in numbers:
    print(number)

# 3rd parameter passed is step by which numbers in the range will be skipped
numbers = range(5, 20, 3)
print(numbers)
for number in numbers:
    print(number)

print("==============")
# without declaring the range or directly using in for loop condition
for number in range(5, 20, 3):
    print(number)
