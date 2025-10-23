# main.py

import sys
import os

# Add parent folder to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db import engine  # now this works
from sqlalchemy import text
import pandas as pd

# Rest of your code...


# 1️⃣ Read table into a DataFrame
q = "SELECT * FROM users;"
data = pd.read_sql(q, engine)
print(data)

# 2️⃣ Insert a user if it does not exist
insert_query = text("""
INSERT INTO users (username, password, email)
SELECT :username, :password, :email
WHERE NOT EXISTS (
    SELECT 1 FROM users WHERE username=:username
)
""")

params = {"username": "johnathon", "password": "hermitpurple", "email": "jojo@example.com"}

with engine.connect() as conn:
    conn.execute(insert_query, params)
    conn.commit()
