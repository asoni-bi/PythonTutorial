# Program to sum each list and compare the two sums and return the list with the larger sum
def larger_sum(lst1, lst2):
    # lst1_sum = 0
    # lst2_sum = 0
    # for number in lst1:
    #     lst1_sum += number
    # for number in lst2:
    #     lst2_sum += number
    # if lst1_sum >= lst2_sum:
    #     return lst1
    # else:
    #     return lst2
    # OR
    # if sum(lst1) >= sum(lst2):
    #     return lst1
    # return lst2
    # OR
    return lst1 if sum(lst1) >= sum(lst2) else lst2


print(larger_sum([1, 9, 5], [2, 3, 7]))
