import pandas as pd
import numpy as np

#create a Dataframe
df=pd.read_csv('student_data (1).csv')
df
ind=df.index
print(np.array(ind))
print(ind.dtype)
print(df.describe())

my_list=(['ali',25,'male'],
         ['ahmed',30,'male'],
         ['sara',22,'female'],
         ['mahmud',34,'male'])
df2=pd.DataFrame(my_list,columns=['Name','Age','Gender'])
print(df2)

dct=[
    {'Name':'ali','Age':25,'Gender':'male'},
    {'Name':'ahmed','Age':30,'Gender':'male'},
    {'Name':'sara','Age':22,'Gender':'female'},
    {'Name':'mahmud','Age':34,'Gender':'male'}
]

iloc=df.iloc[:,:4]
print(iloc)
name=df.rename(columns={'FullName': 'Name'})
print(name)

#Delete index
dlt=df.drop('StudentID',axis=1,inplace=True)
print(dlt)

df.loc[0,'StudentID']=1001
print(df)

#start with new word
c=df.loc[df['Location'].str.contains(f'^d',case=False)]
print(c)
#end with  certain word
d=df.loc[df['Location'].str.contains(f'a$',case=False)]
print(d)
#contains mutiple  word
d=df.loc[df['Location'].str.contains(f'^[ad]',case=False)]
print(d)
#Adding new column
df['Total Marks']=df['Data Structure Marks']+df['Algorithm Marks']+df['Python Marks']
print(df)
#condition based column
df['Excelent']=np.where(df['Total Marks']>=270,'A+','A')
print(df)

#unique function
df['FullName']=df['FullName'].unique()
print(df['FullName'])
print(len(df['FullName']))
#full dataser unique values
print(df.nunique())
#check null values
print(df.isnull())
print(df.isnull().sum())
print('NotNull in DS:',df['Data Structure Marks'].notnull().sum())
#Duplicated vlaues
print('Number of duplicated values in Location:',df['Location'].duplicated().sum())
#delete duplicated values
print(df)
a=df.dropna(how='all',inplace=True)
print('number:',a)
print(df.fillna(0,inplace=True))
print(df['Algorithm Marks'].fillna(df['Algorithm Marks'].mean(),inplace=True))

#statistical function
print(df['Data Structure Marks'].sum())
print(df['Data Structure Marks'].mean())
print(df['Data Structure Marks'].max())
print(df['Data Structure Marks'].min())
print(df['Data Structure Marks'].std())
#highest frequency value
print(df['Data Structure Marks'].mode())
#correlation
print(df[['Data Structure Marks','Algorithm Marks']].corr())
#Row wise sum
df['sm']=df.iloc[::,1:4].sum(axis=1)
print(df)
#custom build function
def grading(marks):
    if marks>=240:
        return 'A+'
    elif marks>=210:
        return 'A'
    else:
        return'Pass'
    
df['Grade']=df['Total Marks'].apply(grading)
print(df)

def marking_system(df):
    a=df['Data Structure Marks']*2
    b=df['Algorithm Marks']*1.5
    c=df['Python Marks']*2
    return a+b+c
df['Probability marks']=df.apply(marking_system,axis=1)
print(df)

#DateTime
df['DateTime']=pd.to_datetime(df['EnrollmentDate'])
print(df['DateTime'])

df['Year']=df['DateTime'].dt.year
print(df['Year'])

df['Month']=df['DateTime'].dt.month
print(df['Month'])

df['Day']=df['DateTime'].dt.day
print(df['Day'])

#Group
group=df.groupby('Instructor')
print(group)

for i,course in group:
    print(i)
    print(course)

print(group.describe())  
    

