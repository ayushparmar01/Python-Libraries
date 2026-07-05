# Handling missing data (dropena and fillna)

import pandas as pd

var = pd.read_csv("C:\\Users\\Lenovo\\Downloads\\pandas.csv")
# print(var)

# print(var.dropna())  # drop along rows

# print(var.dropna(axis = 0))  # drop along columns

# print(var.dropna(how="all")) # missing values (NaN) ko remove karne ke liye

# var = var.dropna(subset=["city"])

# var = var.dropna()  # to remove the NaN
# print(var)

# var = var.dropna(thresh= 1)
# print(var)


## FILLNA:)

# var = var.fillna("python")
# print(var)

# var = var.fillna({"Last Name":"python", "Company":"C", "City": "java"})
# print(var)

# var = var.ffill()       # to fill the forward or previous data
# print(var)

# var = var.bfill()           # ro fill the backward data
# print(var)


# var.fillna("ayush", inplace=True)  # to fill the ayush in the place of NaN
# print(var)

var = var.fillna("python", limit=1)
print(var)