## copy vs view numpy python in arrays

import numpy as np

## COPY:)

var = np.array([1,2,3,4])

co = var.copy()

var[1]= 40
print("var:", var)
print("copy:", co)

## VIEW:)

x = np.array([9,8,7,6,5])
x[1] = 80
vi = x.view()

print("x :", x)
print("view: ",vi)