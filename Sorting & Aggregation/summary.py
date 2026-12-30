# df["Coulmn Name"].mean()
# df["Coulmn Name"].sum()
# df["Coulmn Name"].min()
# df["Coulmn Name"].max()

import pandas as pd

data = {
    "Name" : ['Arun', 'Varun', "Tarun"],
    "Age" : [10,12,8],
    "Salary": [10000,50000,30000]
}
df = pd.DataFrame(data)
avg_salary = df["Salary"].mean()
print(avg_salary)

