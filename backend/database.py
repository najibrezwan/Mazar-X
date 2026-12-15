import sqlite3

DATABASE_NAME = "mazar_x.db"

def connect_database():
connection = sqlite3.connect(DATABASE_NAME)
return connection

def create_tables():
connection = connect_database()
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    password TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    seller_id INTEGER
)
""")

connection.commit()
connection.close()

if name == "main":
create_tables()
print("MAZAR X database is ready!")
