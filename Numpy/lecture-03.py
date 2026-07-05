## Creating Numpy Arrays:

import numpy as np
# x  = [1,2,3,4]
# y = np.array(x)
# print(y)
# print(type(y))
# print(y.ndim)       # show the dimension of the array


## show the array in output using list

# l =[]
# for i in range(1,5):
#     int_1 = int(input("enter: "))
#     l.append(int_1)

# print(np.array(l))    
# print(type(l))


## create 2D array

# ar2 = np.array([[1,2,3,4],[1,2,3,4]])
# print(ar2)
# print(ar2.ndim)

## Create 3D array

ar3 = np.array([[[1,2,3,4],[2,3,4,5],[3,4,5,6]]])
print(ar3)
print(ar3.ndim)

## Create multidimensional array
arn = np.array([1,2,3,4],ndmin = 10 )
print(arn)
print(arn.ndim)