import datetimefunctions

birth_year = int(input("Enter your birth_year: "))  # input is always considered as string type, so convert str to int

current_year = datetime.date.today().year

age = current_year - birth_year

print("Your age is: " + str(age))  # concatenation need str type, so convert int to str
