import pandas as pd
import mysql.connector

print("=" * 50)
print("Employee ETL Started")
print("=" * 50)
print("Reading CSV...")
df = pd.read_csv("data/employees.csv")
print(f"{len(df)} rows loaded.")

#print(df.head())

#print(df.info())

#print(df.isnull().sum())

before = len(df)
df = df.drop_duplicates()
duplicates_removed = before - len(df)
print(f"Duplicates removed: {duplicates_removed}")

before = len(df)
df = df.dropna()
missing_removed = before - len(df)
print(f"Rows removed due to missing values: {missing_removed}")

df["city"]=df["city"].str.strip()

df["department"] = df["department"].str.upper()
#print(df)

print("Connecting to MySQL...")
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="rajbir123",
    database="employee_etl"
)
print("Connected successfully.")

cursor = conn.cursor()

print("Checking if employees table exists...")
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    emp_id INT PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(50),
    salary FLOAT,
    city VARCHAR(50)
)
""")
print("Table ready.")

print("Loading data into MySQL...")
inserted = 0
for row in df.itertuples(index=False):

    cursor.execute(
        """
        INSERT IGNORE INTO employees
        VALUES (%s,%s,%s,%s,%s)
        """,
        row
    )
if cursor.rowcount == 1:
    inserted += 1
print(f"{inserted} rows inserted.")

conn.commit()
print("Data loaded successfully.")

cursor.close()
conn.close()
print("ETL Completed Successfully.")