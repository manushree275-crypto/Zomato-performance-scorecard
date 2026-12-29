
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

# Load original datasets
restaurants = pd.read_csv(DATA_DIR / "p203_restaurants.csv")
orders = pd.read_csv(DATA_DIR / "p203_orders.csv")

print("Original dataset sizes:")
print("Restaurants:", restaurants.shape)
print("Orders:", orders.shape)

# Clean column names
restaurants.columns = restaurants.columns.str.strip()
orders.columns = orders.columns.str.strip()

# Convert order date into datetime
orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

# Remove duplicate records if any
restaurants = restaurants.drop_duplicates()
orders = orders.drop_duplicates()

# Check missing ratings without replacing them
missing_ratings = orders["rating"].isna().sum()

# Check invalid dates
invalid_dates = orders["order_date"].isna().sum()

# Save cleaned datasets
OUTPUT_DIR.mkdir(exist_ok=True)

restaurants.to_csv(
    OUTPUT_DIR / "cleaned_restaurants.csv",
    index=False
)

orders.to_csv(
    OUTPUT_DIR / "cleaned_orders.csv",
    index=False
)

print("\n========== CLEANING SUMMARY ==========")
print("Restaurants after cleaning:", len(restaurants))
print("Orders after cleaning:", len(orders))
print("Missing ratings preserved:", missing_ratings)
print("Invalid dates:", invalid_dates)

print("\nCleaned datasets saved successfully!")
