import mysql.connector
import pandas as pd


# Connection settings
conn = mysql.connector.connect(
    host="localhost",          # usually localhost
    user="root",      # your MySQL user
    password="MLMecham123",  # your MySQL password
    database="pokemon"         # the schema you want to load into
)
cursor = conn.cursor()


q = '''
SELECT *
FROM users;
'''

data = pd.read_sql(q, conn)

print(data)