import pandas as pd

data = {
    "Name" : ['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age" : [28,34,42,51,29,32,46,22],
    "Salary" : [50000,40000,45000,35000,42000,60000,70000,55000],
    "performance Score": [85,92,97,82,78,81,96,71]

}

df = pd.DataFrame(data)
print(df)

# # changing values
# # df.loc[row_index, "column name"] = new_value
# df.loc[0,"Salary"] = 70000
# print(df)


# # increasing salary by 5%
# df['Salary'] = df['Salary'] * 1.05
# print(df)