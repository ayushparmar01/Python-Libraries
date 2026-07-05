# BASICS OF DATAFRAME IN PANDAS

import pandas as pd

l=[1,2,3,4,5,6]

var = pd.DataFrame(l)
print(var)
print(type(var))

# DICTIONARY:)

# d = {"a":[1,2,3,4,5],"s":[1,2,3,4,5],"d":[1,2,3,4,5], "l":[1,2,3,4,5]}

# var1 = pd.DataFrame(d)  # to give all data
# var1 = pd.DataFrame(d, columns=["a","l"]) # to give only selected column
# var1 = pd.DataFrame(d, columns=["a","l"],index=["a","s","d","f","g"])  # to change the serial no

# print(type(var1))
# print(var1)
# print(var1["a"][2])

# # LISTS:)

# list_1 = [[1,2,3,4,5],[11,12,13,14,15]]

# var2 = pd.DataFrame(list_1)
# print(type(var2))
# print(var2)

# # SERIES:)

sr = {"s":pd.Series([1,2,3,4]),"r":pd.Series([1,2,3,4])}

var3 = pd.DataFrame(sr)
print(var3)