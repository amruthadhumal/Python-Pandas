import pandas as pd 

# customer dataframe
df_customers = pd.DataFrame ({
            'CustomerID':[1,2,3],
            'Name': ['Ramesh','Suresh','Kalpesh']
})

# order dataframe
df_orders = pd.DataFrame ({
            'CustomerID':[1,2,4],
            'OrderAmount': [250,450,350]
})

# merge
df_merged_inner = pd.merge(df_customers,df_orders,on="CustomerID", how="inner")
print("Inner join")
print(df_merged_inner)

df_merged_outer = pd.merge(df_customers,df_orders,on="CustomerID", how="outer")
print("Outer join")
print(df_merged_outer)

df_merged_left = pd.merge(df_customers,df_orders,on="CustomerID", how="left")
print("Left join")
print(df_merged_left)

df_merged_right = pd.merge(df_customers,df_orders,on="CustomerID", how="right")
print("Right join")
print(df_merged_right)
