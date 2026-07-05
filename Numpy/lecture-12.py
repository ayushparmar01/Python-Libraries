## iterating in numpy arrays

import numpy as np

## FOR 1D ARRAY
# var = np.array([9,8,7,6,5,4])
# print(var)
# print()
# for i in var :
#     print(i)

# ## FOR 2D ARRAY
# var1 = np.array([[1,2,3,4],[1,2,3,4]])  
# print(var1)  

# for j in var1 :
#     print(j)

# print()
# for k in var1:
#     for l in k:
#         print(l)   


# FOR 3D ARRAY

# var3 = np.array([[[1,2,3,4],[2,3,4,5],[3,4,5,6]]])
# print(var3)
# print(var3.ndim)
# print()


# for i in var3 :
#     for j in i :
#         for k in j :
#             print(k) 


var3 = np.array([[[1,2,3,4],[2,3,4,5],[3,4,5,6]]])
# print(var3)
# print(var3.ndim)
# print()

for i in var3:
    print(i)
for i in np.nditer(var3,flags=['buffered'],op_dtypes=["S"]):
    print(i)

for i,d in np.ndenumerate(var3):
    print(i,d)    