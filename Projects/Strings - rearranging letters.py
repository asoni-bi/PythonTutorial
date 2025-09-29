# function to generate username which first 3 letter from 1st name and 1st four letters from last name
def username_generator(first_name, last_name):
    user_name = first_name[:3] + last_name[:4]
    return user_name


print(username_generator("Abe", "Simpson"))


# function to generate a string where last letter of the input string becomes 1st
# and all other letters shift right by one index position
def password_generator(user_name):
    # password = user_name[-1] + user_name[:-1]
    # return password
    # OR
    password = ""
    for i in range(len(user_name)):
        password = password + user_name[i - 1]
    return password


print(password_generator("AbeSimp"))
# OR
print(password_generator(username_generator("Abe", "Simpson")))
