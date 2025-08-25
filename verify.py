import sqlite3
conn = sqlite3.connect("search.db")
cur = conn.cursor()
cur.execute("SELECT count(*) FROM documents;")
print("Number of records:", cur.fetchone()[0])
conn.close()
