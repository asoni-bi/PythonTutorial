# Write your substring_between_letters function here:
def substring_between_letters(word, start, end):
    if start in word and end in word:
        # or: if start_ind > -1 and end_ind > -1:  --> index returned -1 means char doesn't exist
        start_index = word.find(start)
        end_index = word.rfind(end)
        return word[start_index+1:end_index]
    else:
        return word


# Uncomment these function calls to test your function:
print(substring_between_letters("apple", "p", "e"))
# should print "pl"
print(substring_between_letters("apple", "p", "c"))
# should print "apple"
print(substring_between_letters("ronaldo", "n", "o"))
