# [1, 1, 2, 3, 5, 8, 13]
def get_f_value(index):
    if index > 1:
        return get_f_value(index - 1) + get_f_value(index - 2)
    else:
        return 1


print(get_f_value(2))


