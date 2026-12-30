import pandas as pd
import sqlite3

# Load CSV files
restaurants = pd.read_csv("data/p203_restaurants.csv")
orders = pd.read_csv("data/p203_orders.csv")

# Create SQLite database
conn = sqlite3.connect("outputs/zomato_analysis.db")

# Import data
restaurants.to_sql("restaurants", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)

# Verify database
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM restaurants")
print("Total restaurants:", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM orders")
print("Total orders:", cursor.fetchone()[0])

# Close connection
conn.close()

print("Zomato database created successfully!")