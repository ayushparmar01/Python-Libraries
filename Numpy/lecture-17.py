## INSERTION AND DELETION NUMPY

import numpy as np

var = np.array([1,2,3,4])
print(var)
v = np.insert(var, (2,4), 40)   # insertion  does not take float values

x = np.append(var,6.5)
print(v)
print(x)

# var1 = np.array([[1,2,3],[1,2,3]])

# v1 = np.insert(var1, 2, [22,23,24], axis = 0)

# print(v1)
# v2 = np.append(var1,[[45,44,23]], axis = 0)
# print(v2)


var3 = np.array([1,2,3,4])
print(var3)
d = np.delete(var3, 2)
print(d)