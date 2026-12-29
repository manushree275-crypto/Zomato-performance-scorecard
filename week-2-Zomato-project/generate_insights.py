
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

df = pd.read_csv(OUTPUT_DIR / "restaurant_scorecard.csv")
orders = pd.read_csv(OUTPUT_DIR / "cleaned_orders.csv")

# Overall business metrics
total_orders = df["total_orders"].sum()
average_rating = orders["rating"].mean()
total_refunds = df["refunded_orders"].sum()
refund_rate = (total_refunds / total_orders) * 100

# Highest and lowest order volume
highest_orders = df.loc[df["total_orders"].idxmax()]
lowest_orders = df.loc[df["total_orders"].idxmin()]

# Highest and lowest rating
highest_rating = df.loc[df["average_rating"].idxmax()]
lowest_rating = df.loc[df["average_rating"].idxmin()]

# Highest refund rate
highest_refund = df.loc[df["refund_rate_percent"].idxmax()]

# Highest delivery variation
highest_variation = df.loc[df["delivery_time_std"].idxmax()]

insights = f"""
ZOMATO CLONE STARTUP - BUSINESS INSIGHTS

1. ORDER VOLUME
The restaurant with the highest order volume is
{highest_orders['restaurant_name']} with
{highest_orders['total_orders']} orders.

The lowest order volume is recorded by
{lowest_orders['restaurant_name']} with
{lowest_orders['total_orders']} orders.

2. CUSTOMER RATINGS
The overall average customer rating is
{average_rating:.2f} out of 5.

The highest-rated restaurant is
{highest_rating['restaurant_name']} with
{highest_rating['average_rating']:.2f} stars.

The lowest-rated restaurant is
{lowest_rating['restaurant_name']} with
{lowest_rating['average_rating']:.2f} stars.

3. REFUND PERFORMANCE
The overall refund rate is {refund_rate:.2f}%.

The highest refund rate is recorded by
{highest_refund['restaurant_name']} at
{highest_refund['refund_rate_percent']:.2f}%.

4. DELIVERY-TIME CONSISTENCY
{highest_variation['restaurant_name']} has the highest
delivery-time variation, with a standard deviation of
{highest_variation['delivery_time_std']:.2f} minutes.

A higher standard deviation indicates less consistent
delivery times.

5. DATA LIMITATION
Some customer ratings are missing. Rating analysis
uses available ratings only.

Total restaurants analysed: {len(df)}
Total orders analysed: {total_orders}
"""

print(insights)

with open(
    OUTPUT_DIR / "business_insights.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(insights)

print("\nBusiness insights saved successfully!")
