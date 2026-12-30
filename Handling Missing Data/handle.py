import pandas as pd

data = {
    "Name" : ['Ram',None,'Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age" : [28,34,42,None,29,32,46,22],
    "Salary" : [50000,40000,45000,None,42000,60000,70000,55000],
    "performance Score": [85,90,97,82,78,81,96,71]

}

df = pd.DataFrame(data)
print(df)

# dropna()
df.dropna(axis=1,inplace=True)
print(df)