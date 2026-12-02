import pandas as pd
import psycopg as psql

# conn = psql.connect(
#     host="localhost",
#     dbname="example_db",
#     user="postgres",
#     password="salikh_06"
# )

# df = pd.read_sql("SELECT * FROM my_contacts;", conn)

# print(df)
# conn.close()
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
db = pd.read_csv(url)
print(db.head())