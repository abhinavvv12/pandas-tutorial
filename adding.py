import pandas as pd

data = {
    "Name" : ['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age" : [28,34,42,51,29,32,46,22],
    "Salary" : [50000,40000,45000,35000,42000,60000,70000,55000],
    "performance Score": [85,92,97,82,78,81,96,71]

}

df = pd.DataFrame(data)
print(df)

# adding columns
df["Bonus"] = df["Salary"] * 0.1
print(df)

# adding column at specific location (inserting)
# df.insert(loc, column name, somedata)
df.insert(0,"Employee ID", [101,102,103,104,105,106,107,108])
print(df)