import pandas as pd

data = {
    "Name" : ['Ram',None,'Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age" : [28,34,42,None,29,32,46,22],
    "Salary" : [50000,40000,45000,None,42000,60000,70000,55000],
    "performance Score": [85,None,97,82,78,81,96,71]

}

df = pd.DataFrame(data)
print(df)

# # fillna()
# # fillna(value, iplace = True)
# df["Name"] = df["Name"].fillna('Unknown',inplace=True)
# int_columns = ["Age",'Salary','performance Score']
# df[int_columns] = df[int_columns].fillna(0)
# print(df)

# filling calculated values
print("modified df")
# df['Age'] = df['Age'].fillna(df['Age'].mean())
df.fillna({'Age': df['Age'].mean()})
print(df)