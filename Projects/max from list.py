
lst = [50, -10, 0, 75, 20]
print(max(lst))

print(max([50, -10, 0, 75, 20]))


def max_num(nums):
    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return largest


print(max_num([50, -10, 0, 75, 20]))