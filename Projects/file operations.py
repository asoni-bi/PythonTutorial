# 1. read file
with open('/Users/astha/PycharmProjects/tutorialProject/Projects/Text Files/file1.txt') as file1:
    print(file1.read())

# 2. OR store the file path in a variable. Also, 'r' is an optional argument for read operation on a file
file_path = "/Users/astha/PycharmProjects/tutorialProject/Projects/Text Files/file1.txt"
file2_path = "/Users/astha/PycharmProjects/tutorialProject/Projects/Text Files/file2.txt"

with open(file_path, 'r') as file1:
    read_file = file1.read()
    print(read_file)

# 3. write in a file. Need to pass 'W' as second argument. It overwrites all contents of the file.
#
with open(file_path, 'w') as file1:
    file1.write("write in me")

# 4. now read to see if the file is overwritten. Note that running this program will execute commands from top
#  and print the overwritten file thrice.
with open(file_path, 'r') as file1:
    read_file = file1.read()
    print(read_file)

print()
print("----------------------------------------------------------------------------")
print()


# opening a file in read and write mode using 'r+' and seek() to point to the beginning of the file
# replace the text in file2_new_content below before running as the text below is already written
# else it will be rewritten every time the program is run

with open(file2_path, 'r+') as file2:
    file2_old_content = file2.read()
    print("**************************************")
    file2.seek(0, 0)
    file2_new_content = "meh\n"
    file2.write(file2_new_content + file2_old_content)
    # bring the cursor back the beginning before reading again
    # else read operation will happen from the end of the file and return nothing
    file2.seek(0, 0)
    print(file2.read())

file3_path = "/Users/astha/PycharmProjects/tutorialProject/Projects/Text Files/file3.txt"
# append mode - simpler way to append new content - w

# BELOW STEPS ARE ADDITIONAL (if we want to ensure that we append in a new line)
# first read whether the last char of the existing content of the file is a new line character
# if yes, we can simply do the write operation
# else we can first write \n and then write the new content
new_content = "hotel pen4"  # update this text to append different content
with open(file3_path, 'r+') as file3:
    existing_content = file3.read()
    if not existing_content.endswith('\n'):
        file3.write('\n')

# append mode
with open(file3_path, 'a') as file3:
    file3.write(new_content)

# Note that the above can also be done in 'r+' mode itself using concatenation
# file3.write(existing_content + new_content)

# read mode to see what we appended
with open(file3_path) as file3:
    print(file3.read())
