# Groupby():)

import pandas as pd

var = pd.DataFrame({"Name": ["a","b","c","d","a","b","a","b","a","c","c","d"],
                    "S_1": [12,13,14,12,13,14,15,23,25,16,10,34],
                    "S_2": [23,24,25,26,27,28,29,30,25,34,35,56]})

# print(var)

var_new = var.groupby("Name")
print(var_new)

# for x,y in var_new:
    # print(x)
    # print(y)
    # print()

# var2 = var_new.get_group("a") # to give the access of data of a

# var2 = var_new.min()
# var3 = var_new.max()
# var4 = var_new.mean()

# print(var2)
# print(var3)
# print(var4)

# li = list(var_new)
# print(li)
# print()