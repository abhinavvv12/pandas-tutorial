# pd.merge(df1, df2, on="Column_Name"0,how="type of join")
import pandas as pd


# Customer dataframe
df_customers = pd.DataFrame({
    'CustomerID': [1,2,3],
    'Name':['Ramesh','Suresh','Mahesh']
 })

# order_dataframe
df_orders = pd.DataFrame({
    'CustomerID':[1,2,4],
    'OrderAmount':[250,450,350]
})

df_merged = pd.merge(df_customers, df_orders, on="CustomerID",how ="inner")
print("inner join")
print(df_merged)
