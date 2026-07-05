# Pandas functions:)

import pandas as pd
csv_1 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv")
# print(csv_1)

# print(csv_1.index)  ## to show the index
# print(csv_1.columns)  # to show the columns

# print(csv_1.describe())   ## to give all information
# print(csv_1.head())  ## to give me the data of top 5

# print(csv_1.tail())  # to give the data of lower 5
# print(csv_1[6:11])  # using slicing method
# print(type(csv_1))   # to give the type of data

# print(csv_1.index.array)  # to convert index number into array

# print(csv_1.to_numpy())   # to convert the array into numpy

# import numpy as np
# v = np.asarray(csv_1)
# print(v)

# print(csv_1.sort_index(axis=0, ascending= False))  # to sort the data


# print(csv_1.loc[0,"employee_idfirst_name"]="python")   # used for label-based indexing


# print(csv_1.loc[[2,3],["employee_idfirst_name", "last_name" ]])


# print(csv_1.iloc[0,1])     # used for position-based indexing


# print(csv_1.drop("employee_idfirst_name",axis=1))
