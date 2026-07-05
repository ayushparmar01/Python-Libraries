## INDEXING AND SLICING IN NUMPY arrays

import numpy as np

## indexing
# for 1d array
# var = np.array([9,8,7,6])
# #               0,1,2,3  indexing
# #              -4,-3,-2,-1

# print(var[1])
# print(var[-3])

# # for 2d array
# var1 = np.array([[9,8,7],[4,5,6]])
# print(var1)
# print(var1.shape)

# print(var1[0,2])

# for 3d array
# var2 = np.array([[[1,2],[6,7]]])
# print(var2)
# print(var2.ndim)

# print(var2[0,1,0])

## slicing
# # for 1D array
# var3 = np.array([1,2,3,4,5,6,7])
# #                0,1,2,3,4,5,6
# print(var3)
# print()
# print("2 to 5: ", var3[1:5])
# print("2 to end: ",var3[1:])
# print("stop: ",var3[::2]) 

# for 2D array

var4 = np.array([[1,2,3,4],[6,7,8,9],[11,12,13,14]])
print(var4)
print()

print(var4[0,1:])