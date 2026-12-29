
import pandas as pd
from pathlib import Path

# Set project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load cleaned datasets
restaurants = pd.read_csv(OUTPUT_DIR / "cleaned_restaurants.csv")
orders = pd.read_csv(OUTPUT_DIR / "cleaned_orders.csv")

# Convert date column
orders["order_date"] = pd.to_datetime(orders["order_date"])

# Calculate KPIs for each restaurant
kpis = orders.groupby("restaurant_id").agg(
    total_orders=("order_id", "count"),
    average_rating=("rating", "mean"),
    rating_count=("rating", "count"),
    refunded_orders=("refunded", "sum"),
    average_delivery_minutes=("delivery_minutes", "mean"),
    delivery_time_std=("delivery_minutes", "std")
).reset_index()

# Calculate refund percentage
kpis["refund_rate_percent"] = (
    kpis["refunded_orders"] / kpis["total_orders"]
) * 100

# Add restaurant details
scorecard = restaurants.merge(
    kpis,
    on="restaurant_id",
    how="left"
)

# Rank restaurants by order volume
scorecard = scorecard.sort_values(
    by="total_orders",
    ascending=False
)

# Save scorecard
scorecard.to_csv(
    OUTPUT_DIR / "restaurant_scorecard.csv",
    index=False
)

print("\n========== RESTAURANT PERFORMANCE SCORECARD ==========")
print(scorecard.to_string(index=False))

print("\nTotal Restaurants:", len(scorecard))
print("Total Orders:", scorecard["total_orders"].sum())

print("\nScorecard saved successfully!")

# Save Top 10 restaurants
top_10 = scorecard.head(10)

top_10.to_csv(
    OUTPUT_DIR / "top_10_restaurants.csv",
    index=False
)

# Save Bottom 10 restaurants
bottom_10 = scorecard.tail(10).sort_values(
    by="total_orders",
    ascending=True
)

bottom_10.to_csv(
    OUTPUT_DIR / "bottom_10_restaurants.csv",
    index=False
)

print("\nTop 10 and Bottom 10 rankings saved successfully!")