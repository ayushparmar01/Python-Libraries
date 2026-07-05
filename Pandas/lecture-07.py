# READ PYTHON CSV FILES:)

import pandas as pd

csv_1 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\SQL\\employee_data csv.csv")  # to print the csv file
print(csv_1)

# csv_2 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv", nrows = 1) # to select particular rows
# csv_2 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv", usecols=["department"]) # to select particular column

# csv_3 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv", skiprows=[0,1,3,5,7,9,11,13,15,17,19,23]) # to skip the the particular rows

# csv_4 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv", index_col="age")  # to edit the serial number

# csv_5 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv", header=2) # to edit the header

# csv_6 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv", names = ["col"])  # to write the col


# csv_7 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv", header = None)  # to write the none
# csv_8 = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\Pandas\\employee_data csv.csv",dtype={"age":"float"})  # to convert the column into float


# print(csv_8)

# print(type(csv_2))