poem_info = "Afterimages:audre lorde:1997"

print(poem_info.upper())
print(poem_info.upper())
print(poem_info.title())
print()
# SPLIT
print(poem_info.split(':'))
poem_info_list = poem_info.split(':')
print(poem_info_list)
print()

# JOIN
poem_info_list_back_to_string = ':'.join(poem_info_list)
print(poem_info_list_back_to_string)
print("----------------------------------------------------")
# STRIP (removes whitespaces(by default) or passed argument from the beginning and end of string
poem_info2 = "    Afterimages:audre lorde:1997    "
poem_info_stripped = poem_info2.strip()
print(poem_info_stripped)

# REPLACE
new_poem_info = poem_info.replace(':', '-')
print(new_poem_info)

print("****************************************************")
# FIND gives_index_of_1st_occurrence of passed character or string
index_of_argument1 = new_poem_info.find('-')
print(index_of_argument1)

index_of_argument2 = new_poem_info.find('After')
print(index_of_argument2)
print()
print("----------------REVERSE FIND----rfind()--looks for the char starting from the end of the string")
name = "ronaldo"
print(name.rfind('o'))

print("----------------------------------------------------")
# FORMAT
titles = ['Afterimages', 'The Shadow', 'Ecstasy', 'Georgia Dusk', 'Parting Before Daybreak', 'The Untold Want', "Mr. Grumpledump's Song", 'Angel Sound Mexico City', 'In Love', 'Dream Variations', 'Dreamwood']
poets = ['Audre Lorde', 'William Carlos Williams', 'Gabriela Mistral', 'Jean Toomer', 'An Qi', 'Walt Whitman', 'Shel Silverstein', 'Carmen Boullosa', 'Kamala Suraiyya', 'Langston Hughes', 'Adrienne Rich']
dates = ['1997', '1915', '1925', '1923', '2014', '1871', '2004', '2013', '1965', '1994', '1987']
for i in range(len(titles)):
    print("The poem {} was published by {} in {}.".format(titles[i], poets[i], dates[i]))
