# how to delete and insert data in pandas

import pandas as pd

# INSERT:)
# var = pd.DataFrame({"A":[1,2,3,4,5], "B":[9,8,7,6,5]})

# print(var)

# var.insert(1,"python",var["A"])

# print(var)

# var["python_12"] = var["A"][:3]
# print(var)


# DELETE:)
var1 = pd.DataFrame({"A":[1,2,3,4,5], "B":[9,8,7,6,5],"C": [11,12,13,14,15]})
# print(var1)

# var2 = var1.pop("B")
# print(var2)

# print(var1)

# # del keyword:)

del var1["A"]
print(var1)