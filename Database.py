
import sqlite3
import pandas as pd

# 1. Load CSV dataset
df = pd.read_csv("hospital_patients_synthetic.csv")

# 2. Connect to SQLite database
conn = sqlite3.connect("patients.db")

# 3. Remove old table to prevent duplicate records
conn.execute("DROP TABLE IF EXISTS patients")

# 4. Create a new patients table
conn.execute("""
CREATE TABLE patients (
    patient_id INTEGER PRIMARY KEY,
    patient_name TEXT,
    age INTEGER,
    gender TEXT,
    blood_group TEXT,
    city TEXT,
    admission_date TEXT,
    department TEXT,
    diagnosis TEXT,
    admission_type TEXT,
    length_of_stay_days INTEGER,
    bill_amount_npr REAL,
    status TEXT
)
""")

# 5. Insert CSV data into the table
df.to_sql("patients", conn, if_exists="append", index=False)

# 6. Display inserted records
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM patients")
total = cursor.fetchone()[0]

print("Database created successfully!")
print("Total patients:", total)

cursor.execute("SELECT * FROM patients LIMIT 10")

for row in cursor.fetchall():
    print(row)

# 7. Close connection
conn.commit()
conn.close()
