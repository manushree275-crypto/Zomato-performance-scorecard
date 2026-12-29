
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load scorecard
df = pd.read_csv(OUTPUT_DIR / "restaurant_scorecard.csv")

# Select top 10 restaurants
top10 = df.nlargest(10, "total_orders").sort_values(
    "total_orders",
    ascending=True
)

# Create chart
plt.figure(figsize=(11, 7))

plt.barh(
    top10["restaurant_name"],
    top10["total_orders"]
)

plt.title(
    "Which 10 Restaurants Received the Highest Number of Orders?",
    fontsize=13
)
plt.xlabel("Total Number of Orders")
plt.ylabel("Restaurant Name")

# Display values on bars
for index, value in enumerate(top10["total_orders"]):
    plt.text(value + 2, index, str(value), va="center")

plt.tight_layout()

# Save chart
plt.savefig(
    OUTPUT_DIR / "top_10_order_volume.png",
    dpi=300
)

plt.show()

print("Chart saved successfully!")


# CHART 2 - MONTHLY AVERAGE RATING TREND

orders = pd.read_csv(OUTPUT_DIR / "cleaned_orders.csv")

orders["order_date"] = pd.to_datetime(orders["order_date"])

# Calculate monthly average ratings
monthly_ratings = (
    orders.dropna(subset=["rating"])
    .groupby(orders["order_date"].dt.to_period("M"))["rating"]
    .mean()
)

monthly_ratings.index = monthly_ratings.index.astype(str)

# Create line chart
plt.figure(figsize=(10, 6))

plt.plot(
    monthly_ratings.index,
    monthly_ratings.values,
    marker="o",
    linewidth=2
)

plt.title(
    "How Did Average Customer Ratings Change Over Time?"
)
plt.xlabel("Month")
plt.ylabel("Average Customer Rating")
plt.ylim(1, 5)
plt.grid(True, alpha=0.3)

# Display rating values
for x, y in zip(monthly_ratings.index, monthly_ratings.values):
    plt.text(x, y + 0.05, f"{y:.2f}", ha="center")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "monthly_rating_trend.png",
    dpi=300
)

plt.show()

print("\nMonthly rating trend:")
print(monthly_ratings)
print("\nChart 2 saved successfully!")


# CHART 3 - TOP 10 RESTAURANTS BY REFUND RATE

# Select top 10 restaurants with highest refund rates
top_refunds = df.nlargest(
    10, "refund_rate_percent"
).sort_values(
    "refund_rate_percent",
    ascending=True
)

plt.figure(figsize=(11, 7))

plt.barh(
    top_refunds["restaurant_name"],
    top_refunds["refund_rate_percent"]
)

plt.title(
    "Which 10 Restaurants Have the Highest Refund Rates?"
)
plt.xlabel("Refund Rate (%)")
plt.ylabel("Restaurant Name")

# Display percentages
for index, value in enumerate(top_refunds["refund_rate_percent"]):
    plt.text(value + 0.1, index, f"{value:.2f}%", va="center")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_10_refund_rates.png",
    dpi=300
)

plt.show()

print("\nTop 10 Restaurants by Refund Rate:")
print(
    top_refunds[
        ["restaurant_name", "refunded_orders",
         "total_orders", "refund_rate_percent"]
    ].to_string(index=False)
)

print("\nChart 3 saved successfully!")


# CHART 4 - DELIVERY TIME CONSISTENCY

# Select 10 restaurants with highest delivery-time variation
inconsistent = df.nlargest(
    10, "delivery_time_std"
).sort_values(
    "delivery_time_std",
    ascending=True
)

plt.figure(figsize=(11, 7))

plt.barh(
    inconsistent["restaurant_name"],
    inconsistent["delivery_time_std"]
)

plt.title(
    "Which 10 Restaurants Have the Most Inconsistent Delivery Times?"
)
plt.xlabel("Delivery Time Standard Deviation (Minutes)")
plt.ylabel("Restaurant Name")

# Display values
for index, value in enumerate(inconsistent["delivery_time_std"]):
    plt.text(value + 0.2, index, f"{value:.2f}", va="center")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_10_delivery_inconsistency.png",
    dpi=300
)

plt.show()

print("\nTop 10 Restaurants by Delivery-Time Variation:")
print(
    inconsistent[
        ["restaurant_name", "average_delivery_minutes",
         "delivery_time_std"]
    ].to_string(index=False)
)

print("\nChart 4 saved successfully!")
