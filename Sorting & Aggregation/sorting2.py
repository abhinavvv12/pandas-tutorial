# df.sort_values(by=[]"Age","Salary"] ascending= True, inplace=True)

import pandas as pd

data = {
    "Name" : ['Arun', 'Varun', "Tarun"],
    "Age" : [10,12,8],
    "Salary": [10000,50000,30000]
}
df = pd.DataFrame(data)

df.sort_values(by=["Age", "Salary"],ascending=[True, False], inplace=True)
print(df)