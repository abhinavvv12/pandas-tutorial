# sorting data
# SORTING DATA 1 COLUMN sort_values()

# df.sort_values(by="Column Name", True/False, inplace= True)

import pandas as pd

data = {
    "Name" : ['Arun', 'Varun', "Tarun"],
    "Age" : [10,12,8],
    "Salary": [10000,50000,30000]
}
df = pd.DataFrame(data)

df.sort_values(by="Age",ascending=True, inplace=True)
print(df)

