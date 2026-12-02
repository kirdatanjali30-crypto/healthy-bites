import sqlite3

conn = sqlite3.connect("healthybites.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    food_name TEXT,
    quantity INTEGER,
    total_price REAL
)
""")

conn.commit()
conn.close()

print("Orders Table Created Successfully!")
