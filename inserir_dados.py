import sqlite3

conn = sqlite3.connect("database.db")

cur = conn.cursor()

cur.execute("""
INSERT INTO urban_problems
(
    category,
    description,
    latitude,
    longitude,
    status
)
VALUES
(
    'buraco',
    'Buraco na avenida principal',
    -22.12,
    -51.39,
    'aberto'
)
""")

conn.commit()
conn.close()

print("Registro inserido.")