## joining & split numpy arrays:)

import numpy as np

## 1. concatenate 
# for 1D array
# var = np.array([1,2,3,4])
# var1 = np.array([9,8,7,6])

# ar = np.concatenate((var,var1))
# print("final array: ", ar)

# # for 2D array
# vr = np.array([[1,2],[3,4]])
# var1 = np.array([[9,8],[7,6]])

# ar_new = np.concatenate((vr,var1),axis = 1)
# print(vr)
# print()
# print(var1)
# print()
# print(ar_new)


##2. stack

var_1 = np.array([1,2,3,4])
var_2 = np.array([9,8,7,6])

a_new1 = np.stack((var_1,var_2),axis = 1) # for axis wise
a_new2 = np.hstack((var_1,var_2))  ## arrange in row wise
a_new3 = np.vstack((var_1,var_2))  ## arrange in column wise
a_new4 = np.dstack((var_1,var_2))  ## arrange in height wise
print("final array: ", a_new1)
print("final array: ", a_new2)
print("final array: ", a_new3)
print("final array: ", a_new4)
# print(a_new)



## SPLIT: spliting breaks one array into multiple:)

var3 =  np.array([1,2,3,4,5,6])
print(var3)

ar = np.array_split(var3,3)
print()
print(ar)
print(ar[0])
print(type(ar))

var4 =  np.array([[1,2],[3,4],[5,6]])
print(var4)

ar4 = np.array_split(var4,3)
ar4 = np.array_split(var4,3,axis=1)
print(ar4)

