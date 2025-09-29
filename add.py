import pandas as pd

data = {
         "Name":['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
         "Age":[28,34,22,30,29,40,25,32],
         "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
         "Performance_Score":[85,90,78,92,88,95,80,89]

}
df = pd.DataFrame(data)
print(df)


#to read and write files
"""
df.read_csv("output.csv")
df.to_csv("output.csv",index=False)
df.to_json('excel.json') 
"""

#print(f'Shape : {df.shape}')
#print(f'Columns names : {df.columns}')

#filter Salary which are greater than 5000
"""
dd = df[df['Salary'] > 50000]
print(dd)
"""

#display 2 columns
"""
subset = df[["Age","Salary"]]
print(subset)
"""

#series = df['Name']
#print(series)

#filtered_rows = df[(df['Age']>30) & (df['Salary'] > 50000)]
#print(filtered_rows)

#print(df.info())
#print(df.describe())


#insert columns
"""
df.insert(0,"Employee Id",[10,20,30,40,50,60,70,80])
print(df)

df.loc[0,'Salary'] = 55000
print(df)
"""

#increasing salary by 5%
"""
df['Salary'] = df['Salary'] * 1.05
print(df)
"""

#to drop the column
"""
df.drop(columns= ["Performance_Score"], inplace=True)
print(df)
"""

#drop multiple columns
"""
df.drop(columns= ["Performance_Score", "Age"], inplace=True)
print(df)
"""