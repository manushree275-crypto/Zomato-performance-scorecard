
import pandas as pd

# Load datasets
restaurants = pd.read_csv("data/p203_restaurants.csv")
orders = pd.read_csv("data/p203_orders.csv")

# Function to inspect data quality
def inspect_data(df, name):

    print("\n==============================")
    print("DATASET:", name)
    print("==============================")

    # Dataset dimensions
    print("\nDataset Shape:")
    print(df.shape)

    # Column information
    print("\nColumn Names:")
    print(df.columns.tolist())

    # Data types
    print("\nData Types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate records
    print("\nDuplicate Records:")
    print(df.duplicated().sum())


# Inspect both datasets
inspect_data(restaurants, "Restaurants")
inspect_data(orders, "Orders")


# STEP 2.4 - INVALID VALUE CHECKS

print("\n========== INVALID VALUE CHECKS ==========")

# 1. Check restaurant IDs
invalid_restaurant_ids = orders[
    ~orders["restaurant_id"].isin(restaurants["restaurant_id"])
]

print("\nInvalid Restaurant IDs:", len(invalid_restaurant_ids))

# 2. Check invalid dates
orders["order_date"] = pd.to_datetime(
    orders["order_date"], errors="coerce"
)

print("Invalid Order Dates:", orders["order_date"].isna().sum())

# 3. Check rating range (expected 1 to 5)
invalid_ratings = orders[
    orders["rating"].notna() &
    (~orders["rating"].between(1, 5))
]

print("Invalid Ratings:", len(invalid_ratings))

# 4. Check refund values
invalid_refunds = orders[
    ~orders["refunded"].isin([0, 1])
]

print("Invalid Refund Flags:", len(invalid_refunds))

# 5. Check negative order values
print("Negative Order Values:",
      (orders["order_value_inr"] < 0).sum())

# 6. Check delivery times
print("Zero or Negative Delivery Times:",
      (orders["delivery_minutes"] <= 0).sum())

# 7. Check promised times
print("Zero or Negative Promised Times:",
      (orders["promised_minutes"] <= 0).sum())

# 8. Check negative refund amounts
print("Negative Refund Amounts:",
      (orders["refund_amount_inr"] < 0).sum())


# STEP 2.5 - DATA CONSISTENCY CHECKS

print("\n========== DATA CONSISTENCY CHECKS ==========")

# 1. Check duplicate order IDs
print("\nDuplicate Order IDs:",
      orders["order_id"].duplicated().sum())

# 2. Check restaurants without orders
restaurants_without_orders = restaurants[
    ~restaurants["restaurant_id"].isin(orders["restaurant_id"])
]

print("Restaurants Without Orders:",
      len(restaurants_without_orders))

# 3. Check refunded orders with zero refund amount
invalid_refund_amounts = orders[
    (orders["refunded"] == 1) &
    (orders["refund_amount_inr"] == 0)
]

print("Refunded Orders With Zero Refund Amount:",
      len(invalid_refund_amounts))

# 4. Check non-refunded orders with refund amounts
unexpected_refunds = orders[
    (orders["refunded"] == 0) &
    (orders["refund_amount_inr"] > 0)
]

print("Non-Refunded Orders With Refund Amount:",
      len(unexpected_refunds))

# 5. Check restaurant coverage
print("Total Restaurants:", restaurants["restaurant_id"].nunique())

print("Restaurants With Orders:",
      orders["restaurant_id"].nunique())


# STEP 2.6 - KPI DATA AVAILABILITY

print("\n========== KPI DATA AVAILABILITY ==========")

# 1. Order Volume
print("\n1. ORDER VOLUME")
print("Required Columns: restaurant_id, order_id")
print("Available:", {"restaurant_id", "order_id"}.issubset(orders.columns))

# 2. Average Rating Trend
print("\n2. AVERAGE RATING TREND")
print("Required Columns: restaurant_id, order_date, rating")
print("Available:", {"restaurant_id", "order_date", "rating"}.issubset(orders.columns))
print("Available Ratings:", orders["rating"].notna().sum())
print("Missing Ratings:", orders["rating"].isna().sum())

# 3. Refund Rate
print("\n3. REFUND RATE")
print("Required Column: refunded")
print("Available:", "refunded" in orders.columns)

# 4. Delivery Time Consistency
print("\n4. DELIVERY TIME CONSISTENCY")
print("Required Columns: restaurant_id, delivery_minutes")
print("Available:", {"restaurant_id", "delivery_minutes"}.issubset(orders.columns))

# 5. Date Range
print("\n5. ORDER DATE RANGE")
print("First Order Date:", orders["order_date"].min())
print("Last Order Date:", orders["order_date"].max())

# 6. Restaurant Coverage
print("\n6. RESTAURANT COVERAGE")
print("Restaurants:", restaurants["restaurant_id"].nunique())
print("Restaurants With Orders:", orders["restaurant_id"].nunique())
