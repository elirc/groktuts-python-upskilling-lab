import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE habits (id INTEGER, name TEXT)")
conn.execute("INSERT INTO habits VALUES (1, 'Run')")
print(conn.execute("SELECT * FROM habits").fetchall())
