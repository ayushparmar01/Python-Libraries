# how to join and append dataframes

import pandas as pd

# var1 = pd.DataFrame({"A":[1,2,3,4],"B":[11,12,13,14]},index=["a","b","c","d"])
# var2 = pd.DataFrame({"C":[10,20,30,40],"D":[11,22,33,44]},index=["a","b","c","d"])


# var1 = pd.DataFrame({"A":[1,2,3,4],"B":[11,12,13,14]},index=["a","b","c","d"])
# var2 = pd.DataFrame({"C":[10,20],"B":[11,22]},index=["a","b"])
# var3 = var2.join(var1, how="outer", lsuffix="_12",rsuffix="_12")
# print(var3)

# inner means intersection and outer means union


## APPEND:)  removed in python 3.0

var1 = pd.DataFrame({"A":[1,2,3,4],"B":[11,12,13,14]})
var2 = pd.DataFrame({"C":[10,20],"B":[11,22]})

var4 = var1.append(var2)
print(var4)