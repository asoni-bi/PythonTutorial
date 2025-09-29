# def count_first_letter(names):
#   my_dict = {}
#   for key in names.keys():
#     first_ltr = list(key)[0]
#     if first_ltr not in my_dict:
#       my_dict[first_ltr] = len(names[key])
#     else:
#       my_dict[first_ltr] += len(names[key])
#   return my_dict

# OR
def count_first_letter(names):
  my_dict = {}
  for key in names.keys():
    first_ltr = key[0]
    if first_ltr not in my_dict:
      my_dict[first_ltr] = 0
    my_dict[first_ltr] += len(names[key])
  return my_dict

# Uncomment these function calls to test your  function:
print(count_first_letter({"Stark": ["Ned", "Robb", "Sansa"], "Snow" : ["Jon"], "Lannister": ["Jaime", "Cersei", "Tywin"]}))
# should print {"S": 4, "L": 3}
print(count_first_letter({"Stark": ["Ned", "Robb", "Sansa"], "Snow" : ["Jon"], "Sannister": ["Jaime", "Cersei", "Tywin"]}))
# should print {"S": 7}