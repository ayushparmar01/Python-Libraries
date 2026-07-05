## MATRIX IN NUMPY ARRAYS:)

import numpy as np  

# var = np.matrix([[1,2,3],[1,2,3]])

# print(var)
# print(type(var))

## ADDITION:)

# var1 = np.matrix([[1,2,3],[1,2,3]])
# var2 = np.matrix([[1,2,3],[1,2,3]])

# print("Addition is: ", var1 + var2)  # substraction also same

## MULTIPLICATION:)

# var1 = np.matrix([[1,2],[1,2]])
# var2 = np.matrix([[1,2],[1,2]])

# print(var1*var2)
# print("Multiplication:", var1.dot(var2))

# var1 = np.matrix([[1,2,3],[1,2,3],[1,2,3]])
# var2 = np.matrix([[1,2,3],[1,2,3],[1,2,3]])
# print(var1*var2)
# print("Multiplication:", var1.dot(var2))

## TRANSPOSE:)

# var3 = np.matrix([[1,2,3],[4,5,6]])
# print(var3)
# print()
# print(np.transpose(var3))
# print()
# print(var3.T)


## SWAPAXES:)

# var4 = np.matrix([[1,2,3],[4,5,6]])
# print(var4)
# print()
# print(np.swapaxes(var4,0,1))

# for square matrix
# var5 = np.matrix([[1,2],[3,4]])
# print(var5)
# print()
# print(np.swapaxes(var5,0,1))


## INVERSE:)

# var6 = np.matrix([[1,2],[3,4]])
# print(var6)
# print()
# print(np.linalg.inv(var6))

# var7 = np.matrix([[1, 2, 3],[0, 1, 4],[5, 6, 0]])
              
              
# print(var7)
# print()
# print(np.linalg.matrix_power(var7, 2))  ## give the power of two of matrix
# print()

# print(np.linalg.matrix_power(var7, 0))  ## give the identity matrix
# print()

## DETERMINANTS:)

var7 = np.matrix([[1, 2, 3],[0, 1, 4],[5, 6, 0]])

print(var7)
print()
print(np.linalg.det(var7))