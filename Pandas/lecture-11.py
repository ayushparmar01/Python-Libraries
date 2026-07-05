# HOW TO MERGE AND CONCATE DATA:)

import pandas as pd

## MERGE:)
var1 = pd.DataFrame({"A": [1,2,3,4], "B": [11,12,13,14]})
var2 = pd.DataFrame({"A": [1,2,3,4], "B": [21,22,23,24]})

# var3 = pd.merge(var1, var2, on="A")  # merge using column A

# var3 = pd.merge(var1, var2, how = "left")  ## left wale column ko sabse pehele fill krna

# var3 = pd.merge(var1, var2, on="A", how="outer", indicator=True)

var3 = pd.merge(var1, var2, left_index= True, right_index= True, suffixes=("name","python"))
# print(var3)



## CONCAT:)

sr1 = pd.Series([1,2,3,4])
sr2 = pd.Series([11,21,31,41])

var2 = pd.concat([sr1, sr2], axis=0)
print(var2)


d1 = pd.DataFrame({"A": [1,2,3,4], "B": [11,12,13,14]})
d2 = pd.DataFrame({"A": [1,2,3,4], "C": [21,22,23,24]})

# var4 = pd.concat([d1,d2], axis=1) # when axis is 1 than arrange will be row wise and when axis is 0 arrange will be column wise.

var4 = pd.concat([d1,d2],axis=1,keys=["d1","d2"])
# print(var4)

