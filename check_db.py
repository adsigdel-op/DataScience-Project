
import sqlite3
import os

db_path = os.path.abspath("patients.db")

print("DATABASE LOCATION:", db_path)
print("DATABASE EXISTS:", os.path.exists(db_path))

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("TABLES:", cursor.fetchall())

cursor.execute("SELECT COUNT(*) FROM patients")
print("TOTAL PATIENTS:", cursor.fetchone()[0])

conn.close()
