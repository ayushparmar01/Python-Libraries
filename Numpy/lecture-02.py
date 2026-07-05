# # numpy array vs python lists.

# %timeit [j**4 for j in range(1, 9)] used in Jupiter notebook

# for list
import timeit

list_time = timeit.timeit(
    stmt='[j**4 for j in range(1, 1000)]',
    number=10000
)

print("List execution time:", list_time)

# for array
import timeit

numpy_time = timeit.timeit(
    stmt='np.arange(1, 1000)**4',
    setup='import numpy as np',
    number=10000
)

print("NumPy execution time:", numpy_time)