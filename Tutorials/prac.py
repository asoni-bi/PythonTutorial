import numpy as np
import sys

# Create large list and array
large_list = list(range(1000000))
large_array = np.array(large_list)

# Memory usage of list
list_size = sys.getsizeof(large_list)
print("List size:", list_size)

# Memory usage of array
array_size = large_array.nbytes
print("Array size:", array_size)

