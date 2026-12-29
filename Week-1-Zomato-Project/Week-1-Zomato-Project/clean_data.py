
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load original datasets
restaurants = pd.read_csv(DATA_DIR / "p203_restaurants.csv")
orders = pd.read_csv(DATA_DIR / "p203_orders.csv")

# Store before-cleaning information
before_restaurants = len(restaurants)
before_orders = len(orders)

before_missing = orders.isna().sum().sum()
before_missing_ratings = orders["rating"].isna().sum() 

before_missing_ratings = orders["rating"].isna().sum()
before_duplicates_restaurants = restaurants.duplicated().sum()
before_duplicates_orders = orders.duplicated().sum()

# Clean column names
restaurants.columns = restaurants.columns.str.strip()
orders.columns = orders.columns.str.strip()

# Remove duplicate records
restaurants = restaurants.drop_duplicates().copy()
orders = orders.drop_duplicates().copy()

# Convert data types
orders["order_date"] = pd.to_datetime(
    orders["order_date"], errors="coerce"
)

numeric_columns = [
    "order_value_inr",
    "promised_minutes",
    "delivery_minutes",
    "refund_amount_inr",
    "rating"
]

for column in numeric_columns:
    orders[column] = pd.to_numeric(
        orders[column], errors="coerce"
    )

# Standardize refunded values
orders["refunded"] = (
    orders["refunded"]
    .astype(str)
    .str.strip()
    .str.lower()
    .map({
        "true": True,
        "false": False,
        "1": True,
        "0": False,
        "yes": True,
        "no": False
    })
)

# Handle invalid values
invalid_counts = {}

invalid_rules = {
    "order_value_inr": orders["order_value_inr"] < 0,
    "promised_minutes": orders["promised_minutes"] <= 0,
    "delivery_minutes": orders["delivery_minutes"] <= 0,
    "refund_amount_inr": orders["refund_amount_inr"] < 0,
    "rating": (
    orders["rating"].notna() &
    ~orders["rating"].between(1, 5)
)
}

for column, condition in invalid_rules.items():
    invalid_counts[column] = int(condition.sum())
    orders.loc[condition, column] = pd.NA

# Invalid dates
invalid_dates = int(orders["order_date"].isna().sum())

# IQR outlier detection
outlier_summary = []

outlier_columns = [
    "order_value_inr",
    "promised_minutes",
    "delivery_minutes",
    "refund_amount_inr"
]

for column in outlier_columns:
    values = orders[column].dropna()

    if len(values) == 0:
        continue

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outliers = (
        (orders[column] < lower_limit) |
        (orders[column] > upper_limit)
    )

    outlier_summary.append({
        "Column": column,
        "Lower Limit": lower_limit,
        "Upper Limit": upper_limit,
        "Outlier Count": int(outliers.sum())
    })

# Missing ratings are intentionally preserved.
missing_ratings = int(orders["rating"].isna().sum())

# Before/after quality summary
after_missing = orders.isna().sum().sum()

summary = pd.DataFrame([
    ["Restaurants", before_restaurants, len(restaurants)],
    ["Orders", before_orders, len(orders)],
    ["Missing values (all columns)", before_missing, after_missing],
    ["Duplicate restaurant rows", before_duplicates_restaurants,
     restaurants.duplicated().sum()],
    ["Duplicate order rows", before_duplicates_orders,
     orders.duplicated().sum()],
   ["Missing ratings", int(before_missing_ratings), missing_ratings]
], columns=["Metric", "Before Cleaning", "After Cleaning"])

# Save invalid value report
invalid_report = pd.DataFrame(
    list(invalid_counts.items()),
    columns=["Column", "Invalid Values Detected"]
)

invalid_report.to_csv(
    OUTPUT_DIR / "invalid_values_report.csv",
    index=False
)
# Save cleaned datasets
restaurants.to_csv(
    OUTPUT_DIR / "cleaned_restaurants.csv", index=False
)

orders.to_csv(
    OUTPUT_DIR / "cleaned_orders.csv", index=False
)

summary.to_csv(
    OUTPUT_DIR / "before_after_summary.csv", index=False
)

pd.DataFrame(outlier_summary).to_csv(
    OUTPUT_DIR / "outlier_detection_report.csv", index=False
)

# Print results
print("\n========== DATA CLEANING SUMMARY ==========")
print(summary.to_string(index=False))

print("\n========== INVALID VALUE COUNTS ==========")
for column, count in invalid_counts.items():
    print(column, ":", count)

print("\n========== OUTLIER DETECTION ==========")
print(pd.DataFrame(outlier_summary).to_string(index=False))

print("\nMissing ratings preserved:", missing_ratings)

print("\nCleaned datasets and reports saved successfully!")
