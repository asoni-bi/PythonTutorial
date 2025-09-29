
numbers = [3, 6, 4, 8, 9, 27, 11, 80]

print(numbers)

# print each number in separate line
for i in numbers:
    print(i)

print("*********************")

for number in range(7):
    print("i am awesome!")

print("*********.....BREAK.....************")
dog_breeds_available_for_adoption = ["french_bulldog", "dalmatian", "shihtzu", "poodle", "collie"]
dog_breed_I_want = "poodle"

for dog_breed in dog_breeds_available_for_adoption:
    print(dog_breed)
    if dog_breed == dog_breed_I_want:
        print("They have the dog I want!")
        break
    print(".....")


print("*****......CONTINUE.....****************")

ages = [12, 38, 34, 26, 21, 19, 67, 41, 17]
for age in ages:
    if age < 21:
        continue
    print(age)

print("********....NESTED LOOPS*************")
sales_data = [[12, 17, 22], [2, 10, 3], [5, 12, 13]]
scoops_sold = 0

for location in sales_data:
    for scoops in location:
        scoops_sold += scoops

print(scoops_sold)
print(".........................................")
# same using while loop
n = 0
# <= will give an error on next line - index out of range
# as the condition will become true for n=8 and list doesn't have index 8
while n < len(numbers):
    print(numbers[n])
    n += 1





