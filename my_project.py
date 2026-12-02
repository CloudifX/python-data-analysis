import pandas as pd
import numpy as np
import psycopg2 as psql
import requests

url = "https://restcountries.com/v3.1/all?fields=name,capital,currencies"
data = requests.get(url).json()
fdata = [ ]
for country in data:
    name = country['name']['common']
    
    
    if 'currencies' in country and country['currencies']:
        currencies_code = list(country['currencies'].keys())[0]
        currencies_name = country['currencies'][currencies_code]['name']
    else:
        currencies_name = None
        
    fdata.append({
        'country':name,
        'currencies':currencies_name
    })
df = pd.DataFrame(fdata)     

conn = psql.connect(
    host = 'localhost',
    database = 'example_db',
    user = 'postgres',
    password = 'salikh_06')
curr = conn.cursor()
curr.execute("DROP TABLE IF EXISTS countries_1")
curr.execute(""" 
CREATE TABLE countries_1 (
    country VARCHAR(50),
    currencies VARCHAR (50)
)    
    """)
conn.commit()
rows = [tuple(x) for x in df.to_numpy()]
query = """
INSERT INTO countries_1 VALUES (%s, %s)
"""
curr.executemany(query,rows)
conn.commit()
curr.close() 