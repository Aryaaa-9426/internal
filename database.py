import sqlite3

conn = sqlite3.connect("hackmeet.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS users")

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT,
    email TEXT,
    college TEXT,
    year TEXT,
    skills TEXT,
    role TEXT,
    experience TEXT,
    github TEXT,
    linkedin TEXT,
    bio TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")