letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

def unique_english_letters(word):
    unique_letter_list = []
    for letter in word:
        if letter in letters:
            if letter not in unique_letter_list:
                unique_letter_list.append(letter)
    print(unique_letter_list)
    return len(unique_letter_list)


print(unique_english_letters("missIssip0pi"))

# OR A BETTER WAY
# def unique_english_letters(word):
#   uniques = 0
#   for letter in letters:
#     if letter in word:
#       uniques += 1
#   return uniques
