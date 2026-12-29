## 3. Data Quality Inspection

Data quality inspection was performed using Python and Pandas.

### Restaurants Dataset

- Total records: 60
- Total columns: 4
- Missing values: 0
- Duplicate records: 0
- Data types: All four columns are object (text).

### Orders Dataset

- Total records: 24,000
- Total columns: 9
- Missing values: 7,279, all found in the rating column.
- Duplicate records: 0
- Data types: Text, integer and float.

### Issues Identified

1. The rating column contains 7,279 missing values (approximately 30.33%).
2. The order_date column is stored as object instead of datetime.
3. No duplicate records were identified in either dataset.

### Initial Recommendations

- Preserve missing ratings instead of replacing them with zero.
- Convert order_date into datetime format before date-based analysis.
- Investigate missing ratings and other potential data quality issues before calculating KPIs.

### Tools Used

Python 3.11 and Pandas.

### Invalid Value Validation

The following checks were performed using Python and Pandas:

- Invalid restaurant IDs: 0
- Invalid order dates: 0
- Invalid ratings: 0
- Invalid refund flags: 0
- Negative order values: 0
- Zero or negative delivery times: 0
- Zero or negative promised times: 0
- Negative refund amounts: 0

Finding: No invalid values were detected in the eight validation checks.

### Data Consistency Validation

The following consistency checks were performed:

- Duplicate order IDs: 0
- Restaurants without orders: 0
- Refunded orders with zero refund amount: 0
- Non-refunded orders with refund amounts: 0
- Total restaurants: 60
- Restaurants with orders: 60

Finding: All 60 restaurants have received orders. Order IDs are unique, and refund flags are consistent with refund amounts. Both datasets are successfully connected through restaurant_id.

## 4. KPI Data Availability Assessment

The available datasets were checked against the four client performance requirements.

### 1. Order Volume
- Required columns: order_id, restaurant_id
- Status: Available.

### 2. Average Rating Trend
- Required columns: rating, restaurant_id, order_date
- Status: Available.
- Available ratings: 16,721.
- Missing ratings: 7,279.

### 3. Refund Rate
- Required column: refunded
- Status: Available.

### 4. Delivery-Time Consistency
- Required columns: delivery_minutes, restaurant_id
- Status: Available.

### Additional Findings
- Total restaurants: 60.
- Total orders: 24,000.
- Data coverage: 1 June 2026 to 30 November 2026.
- All four required KPIs have supporting columns.

### Limitation
Approximately 30.33% of orders have missing ratings. Rating analysis will use available ratings, and missing data will be disclosed in the final report.