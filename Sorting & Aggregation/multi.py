import pandas as pd

data = {
    "Name" : ['Arun', 'Varun', "Tarun","Karun","Narun","Marun"],
    "Age" : [28,34,28,27,34,35],
    "Salary": [10000,50000,30000,40000,20000,35000]
}
df = pd.DataFrame(data)

grouped = df.groupby(["Age","Name"])["Salary"].sum()
print(grouped)