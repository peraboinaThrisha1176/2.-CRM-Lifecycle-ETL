
import sqlite3
import pandas as pd
import os

DB_PATH = "output/crm_warehouse.db"
SQL_PATH = "sql/analytics.sql"
RESULT_PATH = "output/analytics_results"

os.makedirs(RESULT_PATH, exist_ok=True)

# Connect to database
connection = sqlite3.connect(DB_PATH)

# Read SQL file
with open(SQL_PATH, "r") as file:
    sql_content = file.read()

# Split queries using semicolon
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

# Execute each query
for i, query in enumerate(queries, start=1):

    print(f"\n========== QUERY {i} RESULTS ==========")

    result = pd.read_sql_query(query, connection)

    print(result.to_string(index=False))

    # Save results as CSV
    output_file = os.path.join(
        RESULT_PATH,
        f"query_{i}_results.csv"
    )

    result.to_csv(output_file, index=False)

    print(f"\nSaved: {output_file}")

connection.close()

print("\nAll SQL analytics completed successfully!")
