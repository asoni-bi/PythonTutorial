# write a program to return the sum if it gets >9000, return 0 if list is empty, return the sum if all nums are added and still sum<9000

def over_nine_thousand(lst):
    lst_sum = 0
    for number in lst:
        lst_sum += number
        if lst_sum > 9000:
            break
    return lst_sum
  # OR
  # lst_sum = 0
  # if lst == []:
  #   return 0
  # else:
  #  for number in lst:
  #    lst_sum += number
  #    if lst_sum > 9000:
  #      return lst_sum
  # return  lst_sum


print(over_nine_thousand([8000, 900, 120, 5000]))
