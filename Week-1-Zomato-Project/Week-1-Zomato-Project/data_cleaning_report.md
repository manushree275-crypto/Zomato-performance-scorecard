# Data Cleaning and Quality Report

## 1. Project Overview

Data cleaning and quality validation were performed on the restaurant and order datasets for the Zomato Clone Startup project using Python and Pandas.

## 2. Dataset Summary

- Original restaurants: 60
- Original orders: 24,000
- Cleaned restaurants: 60
- Cleaned orders: 24,000

## 3. Cleaning Activities

- Removed duplicate records.
- Standardized column names.
- Converted order dates into datetime format.
- Converted numerical columns into appropriate numeric types.
- Standardized refunded values.
- Identified invalid numerical values.
- Preserved missing customer ratings without replacing them with artificial values.

## 4. Missing Value Treatment

A total of 7,279 missing customer ratings were identified.

These ratings were preserved as missing values because assigning artificial ratings could distort customer satisfaction analysis.

Orders without ratings remain available for other KPI calculations.

## 5. Outlier Detection

The Interquartile Range (IQR) method was used to identify statistical outliers.

| Column | Outlier Count |
|---|---:|
| Order Value | 720 |
| Promised Minutes | 0 |
| Delivery Minutes | 671 |
| Refund Amount | 927 |

Outliers were flagged for review rather than automatically deleted because unusually high values may represent genuine business transactions or delivery delays.

## 6. Before and After Cleaning

| Metric | Before | After |
|---|---:|---:|
| Restaurants | 60 | 60 |
| Orders | 24,000 | 24,000 |
| Missing Values | 7,279 | 7,279 |
| Duplicate Restaurant Rows | 0 | 0 |
| Duplicate Order Rows | 0 | 0 |

## 7. Generated Deliverables

- cleaned_restaurants.csv
- cleaned_orders.csv
- before_after_summary.csv
- outlier_detection_report.csv

## 8. Conclusion

The datasets were cleaned and validated while preserving legitimate business records and missing customer ratings. Statistical outliers were identified and documented for further investigation. The cleaned datasets are ready for restaurant KPI analysis, subject to review of flagged values.