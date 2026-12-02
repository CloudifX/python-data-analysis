import pandas as pd 
import numpy as np
import psycopg2 as psql
data  = {
    'name':['Ali', None, 'Sarvar', 'Jamshid', None, 'Hasan'],
    'age':[None, 21, 20, None, 19, None], 
    'grade':[90, 85, None, 75, 87, 95],
    'city':['Tashkent', None, "Bukhara", None, 'Fergana', 'Namangan']
    }
df =pd.DataFrame(data)
a = df.head(1)
b= df.info()
mean = df['age'].mean()
gmean = df['grade'].mean()
df['age'] = df['age'].fillna(mean)
df['grade'] = df['grade'].fillna(gmean)
df['exam_result'] = np.where(df['grade']>85, 'Pass', 'Fail')
df['age_category'] = np.where(df['age']<=20, 'young', 'adult') 
name_mode = df['name'].mode()[0]
city_mode = df['city'].mode()[0]

df['name'] = df['name'].fillna(name_mode)
df['city'] = df['city'].fillna(city_mode)

print(df)
conn  = psql.connect (
    host = 'localhost',
    database = 'postgres',
    user = 'postgres',
    password = 'salikh_06')

cur  = conn.cursor()
cur.execute("SELECT version();")
print(cur.fetchone())
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    name VARCHAR(50),
    age FLOAT,
    grade FLOAT,
    city VARCHAR(50),
    exam_result VARCHAR(10),
    age_category VARCHAR(10)
)
""")
conn.commit()
rows = [tuple(x) for x in df.to_numpy()]
query = """
INSERT INTO students VALUES (%s, %s, %s, %s, %s, %s)
"""
cur.execute("TRUNCATE TABLE students;")
cur.executemany(query,rows)
conn.commit()