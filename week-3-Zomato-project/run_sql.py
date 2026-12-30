import sqlite3

# Connect to database
conn = sqlite3.connect("outputs/zomato_analysis.db")

# Read SQL query
with open("src/week3_sql_analysis.sql", "r") as file:
    query = file.read()

# Execute query
cursor = conn.cursor()
cursor.execute(query)

# Display results
results = cursor.fetchall()

for row in results:
    print(row)

conn.close()