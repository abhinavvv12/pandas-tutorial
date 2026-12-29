"""
1- how big is your dataset
2 - what are the names of columns

shape and columns
"""

import pandas as pd

data = {
    "Name" : ['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age" : [28,34,42,51,29,32,46,32],
    "Salary" : [50000,40000,45000,35000,42000,60000,70000,55000],
    "performance Score": [85,92,97,82,78,81,96,71]

}

df = pd.DataFrame(data)
print(df)
print(df.shape)
print(df.columns)