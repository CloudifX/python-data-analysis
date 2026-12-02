import pandas as pd 
import numpy as np
import psycopg2 as psql
import requests
df = 'https://fakestoreapi.com/products'
fdata = requests.get(df).json()
data = pd.DataFrame(fdata)
duplicates_counts = data['category'].duplicated().sum()
drop_duplicates = data['category'].drop_duplicates()
columns = data.columns
print (data.drop_duplicates(subset = 'category', keep = 'first'))
print(columns)