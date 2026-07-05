# Create Numpy Array using numpy function

import numpy as np

# ARRAY FILLED WITH ZEROES:
ar_zero = np.zeros(4)
ar_zero1 = np.zeros((3,4))
print(ar_zero)
print()
print(ar_zero1)

# ARRAY FILLED WITH ONES:
ar_one = np.ones(4)
print(ar_one)

# CREATE AN EMPTY ARRAY:
ar_em = np.empty(4)
print(ar_em)    # print the previous data element

# AN ARRAY WITH A RANGE OF ELEMENTS:
ar_rn = np.arange(4)
print(ar_rn)

# ARRAY DIAGONAL ELEMENT FILLED WITH 1'S
ar_dia = np.eye(3)
print(ar_dia)  # show the diagonal element

ar_dia = np.eye(3,5)
print(ar_dia) 

# CREATE AN ARRAY WITH VALUES THAT ARE SPACED LINEARLY IN
# A SPECIFIED INTERVAL
ar_lin = np.linspace(1,10,num=5)
print(ar_lin)

# np.linspace(start, stop, num)
