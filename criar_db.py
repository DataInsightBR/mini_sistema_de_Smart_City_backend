import sqlite3

conn = sqlite3.connect("database.db")

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS urban_problems (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    category TEXT NOT NULL,

    description TEXT,

    latitude REAL NOT NULL,

    longitude REAL NOT NULL,

    status TEXT DEFAULT 'aberto',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

conn.close()

print("Banco criado.")