import pandas as pd

data = {
          'Name': ['Ravi','Ravi','Anu','Anu','Kiran','Kiran'],
          'Department': ['IT','IT','HR','HR','IT','HR'],
          'Month': ['Jan','Feb','Jan','Feb', 'Jan','Feb'],
          'Salary': [30000, 32000, 28000, 29000, 35000, 36000]
}


df=pd.DataFrame(data)
print(df)
#task1
c=df.groupby('Department')['Salary'].count()
print(c)
#task2
d=df.groupby('Department')['Salary'].mean()
print(d)
#task3
e=df.groupby('Department')['Name'].count()
print(e)
#task4
f=df.groupby('Department')['Salary'].max()
print(f)
#task5
m=df.groupby('Department')['Salary'].min()
print(m)
#task6
n=df.groupby('Name')['Salary'].sum()
print(n)
#task7
x=df.groupby(['Department','Month'])['Salary'].mean()
print(x)
#task8
y=df.groupby('Department')['Salary'].agg(['max','min','count','mean','sum'])
print(y)
#task9
print("--------------------task9----------------------")
z = df.groupby("Department").agg(avg_salary=("Salary", "mean"),total_salary=("Salary", "sum"),max_salary=("Salary", "max"),min_salary=("Salary", "min"))
print(z)
#task 9 another exmple:
t=df.groupby("Name").agg(average_salary=('Salary','max'))
print(t)
#task10
print("-----------------------after reseting index-------------------------")
r=t.reset_index()
print(r)
                         
