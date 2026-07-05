# Pivot table and melt functions

import pandas as pd


## MELT FUNCTIONS:)

var = pd.DataFrame({"days":[1,2,3],"eng":[10,12,14],
                    "maths":[17,18,19]})
# print(var)

var1 = pd.melt(var,id_vars=["days"],var_name="python",value_name="ayush")
print(var1)


## PIVOT():)

var = pd.DataFrame({"days":[1,2,3,4,5,6],
                    "st_name":["a","b","a","a","b","b"], "eng":[10,12,14,15,16,12],
                    "maths":[17,18,19,13,14,16]})

var2 = var.pivot(index="days",columns="st_name",values="eng")
# print(var2)


var = pd.DataFrame({"days":[1,1,1,1,2,2],
                    "st_name":["a","b","a","a","b","b"], "eng":[10,12,14,15,16,12],
                    "maths":[17,18,19,13,14,16]})

var3 = var.pivot_table(index="st_name",columns="days",
                       aggfunc="mean",margins="True")

# print(var3)