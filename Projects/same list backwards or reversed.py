# Program to check if the 2nd list is same as the 1st backwards, return True if it is, else return False

def reversed_list(lst1, lst2):
    for index in range(len(lst1)):
        if lst1[index] != lst2[len(lst2) - 1 - index]:
            return False
    return True
# OR using python's reverse function
# def reversed_list(lst1, lst2):
#     lst2.reverse()
#     return True if lst1 == lst2 else False


print(reversed_list([1, 2, 3], [3, 2, 1]))
print(reversed_list([1, 5, 3], [3, 2, 1]))
