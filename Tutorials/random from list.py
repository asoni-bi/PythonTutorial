from random import choice, sample


def rand_list(mylist):
    new_list = []
    for i in range(4):
        new_list.append(choice(mylist))
    return new_list


arg_list = [33, 66, 45, 8, 0, -1, 34]
print(rand_list(arg_list))

# OR

print(sample(arg_list, 3))
