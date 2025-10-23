import sqlite3
import os

# Make sure the data folder exists
os.makedirs("data", exist_ok=True)

DB_PATH = "data/pokemon.db"

# Connect
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS test_table (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL
)
""")

# Insert 3 users
users = [(f"User{i}",) for i in range(1, 101)]
cursor.executemany("INSERT OR IGNORE INTO test_table (username) VALUES (?)", users)

# Query and print all users
cursor.execute("SELECT * FROM test_table")
all_users = cursor.fetchall()

for user in all_users:
    print(user)

# Save and close
conn.commit()
conn.close()
