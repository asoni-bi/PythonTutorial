def contains(big_string, little_string):
    if little_string in big_string:
        return True
    return False


print(contains("watermelon", "melon"))
print(contains("watermelon", "berry"))


def common_letters(string_one, string_two):
    new_list = []
    for letter in string_one:
        for i in range(len(string_two)):
          if letter == string_two[i] and letter not in new_list:
            new_list.append(letter)
    return new_list


print(common_letters("banana", "cream"))

