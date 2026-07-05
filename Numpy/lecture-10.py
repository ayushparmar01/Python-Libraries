# ##  learn broadcasting in numpy arrays.
# Broadcasting is the ability of NumPy to perform arithmetic operations 
# on arrays of different shapes by automatically expanding the smaller 
# array to match the larger array.

import numpy as np

var1 = np.array([1,2,3])
print(var1.shape)
print()
print(var1)
print()

var2 = np.array([[1],[2],[3]])
print(var2.shape)
print()
print(var2)
print()

print(var1+var2)



x = np.array([[1],[2]])
print(x.shape)

y = np.array([[1,2,3],[1,2,3]])
print(y.shape)

print(x+y)