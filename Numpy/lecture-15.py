# Numpy Arrays function

import numpy as np

## SEARCH:)

# var = np.array([1,2,3,4,2,5,2,5,6,7])
# index         0,1,2,3,4,5,6,7,8,9
# x = np.where( (var%2) == 0 )
# print(x)


## SEARCH SORTED ARRAY:)

# var1 = np.array([1,2,3,4,9,10])
# index         0,1,2,3,4,5,6
# x1 = np.searchsorted( var1,5 )
# x1 = np.searchsorted( var1,[5,6,7],side="right" )
# print(x1)
# print(x1)

## SORT:)

# var2 = np.array([4,2,3,1,12,5,22,52,6,7])
# # index         0,1,2,3,4,5,6,7,8,9,10,11

# print(np.sort(var2))

# var3 = np.array(["a", "s", "d", "f"])
# print(np.sort(var3))


# var3 = np.array([[4,2,3],[1,12,5],[22,52,6]])
# print(np.sort(var3))


## FILTER:)

var_3 = np.array(["a", "s", "d", "f"])

f = [True, False, True, False]

new_a = var_3[f]

print(new_a)
print(type(new_a))