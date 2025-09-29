import pandas as pd 
data = {
            "Name":['Arun', 'Varun','Karun'],
            "Age": [28,34,22],
            "Salary":[10000,20000,30000]
       }
df= pd.DataFrame(data)
print(df)

#sort 1 column
df.sort_values(by='Age',ascending=False,inplace=True)
print('Sorted Age by descending')
print(df)

#sort multiple columns
df.sort_values(by=["Age","Salary"],ascending=[True,False],inplace=True)
print('Sorted Age & Salary by descending')
print(df)
