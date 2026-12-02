import pandas as pd 
df = pd.read_csv(
    r'c:\Users\Shoxrux\Downloads\archive\Unclean Dataset.csv',
    encoding='ISO-8859-1',
   sep=r'\s*,\s*|\s*\|\s*',
    on_bad_lines='skip',
    engine='python',
    index_col=False
    )
df.columns = df.columns.str.strip()
head = df.head()
# print(head)
info = df.info()
# print(info)
# print(df.isnull().sum())
df['Gender']= df['Gender'].fillna('Unknown')
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
mean_age = df['Age'].mean()
df['Age'] = df['Age'].fillna(mean_age)
df['Total_Payments'] = df['Total_Payments'].astype(str).str.replace('$', '', regex=False).str.strip()
df['Total_Payments'] = pd.to_numeric(df['Total_Payments'], errors='coerce')
df['Total_Payments'] = df['Total_Payments'].ffill()
df['Last_Name'] = df['Last_Name'].fillna('Unknown')
df['First_Name'] = df['First_Name'].fillna('Unknown')
df['Course'] = df['Course'].fillna('Unknown')
df['Enrollment_Date'] = pd.to_datetime(df['Enrollment_Date'], errors = 'coerce')
frequent_date = df['Enrollment_Date'].mode()[0]
df['Enrollment_Date'] = df['Enrollment_Date'].fillna(frequent_date)
df['Student_ID'] = range(1, len(df) + 1)
df.loc[df['Student_ID']==17, 'Course']='Data Science'
print(df.info())
# df.to_csv(r'c:\Users\Shoxrux\Desktop\python\Cleaned_Dataset.csv', index=False)
print (df['Age'])
