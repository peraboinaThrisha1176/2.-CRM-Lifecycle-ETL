
import pandas as pd
import sqlite3
import os

OUTPUT_PATH = "output"
DB_PATH = os.path.join(OUTPUT_PATH, "crm_warehouse.db")

os.makedirs(OUTPUT_PATH, exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

# Load cleaned CSV files into database
files = {
    "leads": "clean_leads.csv",
    "activities": "clean_activities.csv",
    "opportunities": "clean_opportunities.csv",
    "orders": "clean_orders.csv",
    "tickets": "clean_tickets.csv",
    "lifecycle_leads": "lifecycle_leads.csv"
}

for table_name, filename in files.items():

    file_path = os.path.join(OUTPUT_PATH, filename)

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(f"{table_name}: {len(df)} records loaded")

# Verify database tables
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""")

print("\nDatabase tables:")
for table in cursor.fetchall():
    print(table[0])

connection.close()

print("\nSQLite database created successfully!")
