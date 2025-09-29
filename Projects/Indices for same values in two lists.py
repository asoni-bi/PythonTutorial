# returns a list that stores indices on which both lists have same values
# assumption - lists are of same length

# using while loop
# def same_values(lst1, lst2):
#     i = 0
#     index_lst = []
#     while i < len(lst1):
#         if lst1[i] == lst2[i]:
#             index_lst.append(i)
#         i += 1
#     return index_lst
list1 = [1, 2, 3]
list2 = [1, 0, 3, 4, 5, 6]
print(min(len(list1), len(list2)))


# using for loop and range
def same_values(lst1, lst2):
    index_lst = []
    for i in range(min(len(lst1), len(lst2))):  # handles lists of different lengths
        if lst1[i] == lst2[i]:
            index_lst.append(i)
    return index_lst


print(same_values([5, 1, -10, 3, 3, 7], [5, 10, -10, 3, 5, 7, 9, 9]))
# print(same_values([], []))
