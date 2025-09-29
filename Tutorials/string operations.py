# operations on string "Happy new year!"

myString = input("Enter a string ")
print(len(myString))

print(myString.upper())
print(myString)

print(myString.find('new'))

print(myString.replace('new', 'frkn new'))
print(myString)

# word not found in string, replacement doesn't happen
print(">>" + myString.replace('Holy', 'Molly'))

# boolean
print('year' in myString)
print('xmas' in myString)

print("------------------------------------------------------------")
sample_str = "AAACGTGCCTTACCACTGGTA"
print(sample_str[0])
print(sample_str[-2])
print(sample_str[-2:])
print(sample_str[:-2])
print(sample_str[:])
print(sample_str[::])
print(sample_str[::-1])
print(len(sample_str))
i = 3
print(sample_str[i:i+3])  # should print CGT
k = 0
new_str = ""
for k in range(0, len(sample_str), 3):  # skips 3 chars everytime and iterate
    new_str = new_str + sample_str[k:k+3] + " "  # returns the 3 char string and we are adding space and updating the str at every iteration

print(new_str)
