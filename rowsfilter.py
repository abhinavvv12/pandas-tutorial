import pandas as pd

data = {
    "Name" : ['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age" : [28,34,42,51,29,32,46,22],
    "Salary" : [50000,40000,45000,35000,42000,60000,70000,55000],
    "performance Score": [85,92,97,82,78,81,96,71]

}

df = pd.DataFrame(data)

high_Salary = df[df["Salary"]>50000]
print("Employees with salary > 50000:")
print(high_Salary)

# filtering rows salary > 50k and age>30
filtered = df[(df['Age']>30) & (df['Salary']>50000)]
print('employees with age > 30 and salary >50000')
print(filtered) 