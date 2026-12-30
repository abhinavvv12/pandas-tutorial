import pandas as pd

data = {
    "Name" : ['Ram','Abhinav','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age" : [28,34,42,None,29,32,46,22],
    "Salary" : [50000,40000,45000,None,42000,60000,70000,55000],
    "performance Score": [85,None,97,82,78,81,96,71]

}

df = pd.DataFrame(data)
print(df)
# linear,polynomial, time

df.interpolate(method="linear", axis=0, inplace=True)
print(df)