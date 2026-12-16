import pandas as pd
#Qn 1 ------------------------------------------------------------------------
# 1. Make a DataFrame of four cities with columns city , state and population .
df = pd.DataFrame({
     'city': ['kathmandu','jhapa','lalitpur','janakpur'],
     'state':['kalanki','birtamode','ekantakuna','ramjanaki'],
     'population':[50000000,2000000,300000,4000000]   
})
# print(df)
# # 2. Print its shape and dtypes .
# print(f"Shape of DataFrame:{df.shape} and Dtypes:\n{df.dtypes}")
# # 3. Print the mean population
# print(f"Mean of population:{df['population'].mean()}")

# df['increased_popu'] = df['population'] * 1.05
# print(df)
df = pd.DataFrame({
    'Name':['biraj','ujwal','ronish','krish','ram','hari','sita','gita'],
    'Class':[13,14,3,4,5,6,7,8],
    'Gpa':[3.42,3.8,3.2,2.8,2.7,2.72,2.88,3.6],
    'faculty':['btech','bba','science','bio','science','bio','computer','math'],
    'No_of sub':[5,5,6,7,8,9,12,7],
    'Gender':['male','male','male','male','male','male','female','female']  
})
# print(df.info())
# print(df.head())
# print(df.shape)
print(df.columns)
print(f"Total Gpa A students:\n {df[(df['Gpa'] > 3.2) & (df['Gpa'] <= 3.6)]}")
df.insert(0,'std_id',[123,124,125,126,127,128,129,1211])
print(df)
