# Write your frequency_dictionary function here:
def frequency_dictionary(words):
  my_dict = {}
  for item in words:
    if item not in my_dict:
        my_dict[item] = words.count(item)
  return my_dict
# Uncomment these function calls to test your  function:
print(frequency_dictionary(["apple", "apple", "cat", 1]))
# should print {"apple":2, "cat":1, 1:1}
print(frequency_dictionary([0,0,0,0,0]))
# should print {0:5}