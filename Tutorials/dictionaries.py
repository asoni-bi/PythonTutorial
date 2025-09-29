# empty dictionary
dict1 = {}

# dict with keys and values
dict2 = {"a": 1, "b": 4, "c": 9, "d": 7}
dict3 = {"a": "water", "b": "earth", "c": "wind", "d": "fire"}
dict4 = {"a": [1, 2, 4], "b": [7, 0, 8], "c": [9, 1, 4]}
dict5 = {"red": "anger", "green": "prosperity", "white": "peace"}

# adding 1 key value to dict
dict2["e"] = 9
print(dict2)

print("******* UPDATE ******")
# adding one or more key value pairs to a dictionary
dict3.update({"e": "nothing", "f": "everything"})
print(dict3)

print()
print("****** check if key exists using IF ******************")
if "s" in dict3:
    print(dict3["s"])
else:
    print("s doesn't exist")

if "b" in dict3:
    print(dict3["b"])
else:
    print("b doesn't exist")

print()
print("******* GET (does the same as above if else statements)*******")
# get function return the value of the passed key
print(dict3.get("c"))
# get can also take a second argument as value to be returned when the key doesn't exist
print(dict3.get("k", "k key doesn't exist"))

print("******* POP ******")
# pop returns the value of the passed key if the key exists and remove the key value pair from the dict
# pop also needs a default value to be passed which is returned if the key doesn't exist
print(dict2)
value_of_passed_key = dict2.pop("e", "100")
print(value_of_passed_key)
print(dict2)  # "e" and its value are removed from dict2
value_of_passed_key = dict2.pop("f", "100")
print(value_of_passed_key)
print(dict2)  # dict2 doesnt change as "f" doesn't exist

print("\n ********** ZIP() and dict comprehenssion **************")
print("example 1")
fruit_list = ["apple", "banana", "strawberry"]
price_list = [2, 1, 4]
zipped_fruits = zip(fruit_list, price_list)  # creates an object
print(zipped_fruits)
fruit_dictionary = {key: value for key, value in zipped_fruits}  # or value in zip(fruit_list, price_list)
print(fruit_dictionary)
print("\nexample 2:")
num_list1 = [1, 2, 3, 4, 5]
squares_dict = {num: num**2 for num in num_list1}
print(squares_dict)
print("\nexample 3:")
num_list2 = [1, 2, 3, 4, 5]
even_squares_dict = {num: num**2 for num in num_list2 if num % 2 == 0}
print(even_squares_dict)

print("\n ********* LIST (returns list of all the keys in dict)*************")
print(dict4)
dict_list = list(dict4)
print(dict_list)

print()
print("************ KEYS() returns a dict_keys object **************")
print(dict5)
dict5_list = list(dict5)
print(dict5_list)
dict5_keys = dict5.keys()
print(dict5_keys)
print("difference between using list(dict) and dict.keys() to get keys of dictionary:")
print("dict5_list will not have \"yellow\" whereas dict5_keys will")
dict5.update({"yellow": "sunny"})
print(dict5_list)
print(dict5_keys)

print("\n ************* VALUES() returns a dict_values object ***************")
print(dict2)
total = 0
for num in dict2.values():
    total += num
print(total)

print("\n*********** .ITEMS()  RETURNS DICT_LIST OBJECT . EACH ELEMENT OF THIS OBJECT IS A TUPLE CONSISTING OF KEY VALUE PAIR")
pct_women_in_occupation = {"CEO": 28, "Engineering Manager": 9, "Pharmacist": 58, "Physician": 40, "Lawyer": 37, "Aerospace Engineer": 9}

for profile, percent in pct_women_in_occupation.items():
  print("Women make up " + str(percent) + " percent of " + profile + "s.")

print("\n***************** MISC 1*******************************")
tarot = {1:	"The Magician", 2:	"The High Priestess", 3:	"The Empress", 4:	"The Emperor", 5:	"The Hierophant", 6:	"The Lovers", 7:	"The Chariot", 8:	"Strength", 9:	"The Hermit", 10:	"Wheel of Fortune", 11:	"Justice", 12:	"The Hanged Man", 13:	"Death", 14:	"Temperance", 15:	"The Devil", 16:	"The Tower", 17:	"The Star", 18:	"The Moon", 19:	"The Sun", 20:	"Judgement", 21:	"The World", 22: "The Fool"}
print(2 in tarot)  #True
print("The Magician" in tarot)  #False

print("\n***************** MISC 2*******************************")
combo_meals1 = {1: ["hamburger", "fries"], 2: ["hamburger", "fries", "soda"], 4: ["veggie burger", "salad", "soda"], 6: ["hot dog", "apple slices", "orange juice"]}
#print(combo_meals1[3])  # there is no key 3, so this will give error "KeyError: 3"
print(combo_meals1[1])

combo_meals2 = {"fries": [1, 5], "tomato": [2, 6]}
print(combo_meals2["fries"])

print("\n***************** MISC 3*******************************")
oscars = {"Best Picture": "Moonlight", "Best Actor": "Casey Affleck", "Best Actress": "Emma Stone", "Animated Feature": "Zootopia"}
for element in oscars:
    print(element)
print()
for element in oscars.values():
    print(element)
