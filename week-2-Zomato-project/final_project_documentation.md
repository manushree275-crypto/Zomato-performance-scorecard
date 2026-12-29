# Zomato Clone Startup – Final Project Documentation

## 1. Project Overview

The objective of this project is to analyse restaurant performance using restaurant and order datasets. The analysis focuses on identifying high-performing and low-performing restaurants based on order volume, customer ratings, refund rates and delivery-time consistency.

## 2. Dataset Description

Two datasets were used:

- **Restaurants Dataset:** 60 restaurants containing restaurant ID, name, cuisine and area.
- **Orders Dataset:** 24,000 order records containing order details, order dates, ratings, refund information and delivery times.

The data covers June 2026 to November 2026.

## 3. Data Cleaning and Validation

Data cleaning and validation were performed using Python and Pandas.

- Checked duplicate records.
- Checked missing values.
- Validated dates and numerical values.
- Preserved missing customer ratings instead of replacing them with zero.
- Confirmed that all 60 restaurants had order records.

A total of 7,279 ratings were missing.

## 4. Key Performance Indicators

The following KPIs were calculated:

1. Order Volume – Total orders received by each restaurant.
2. Average Rating – Average customer rating for each restaurant.
3. Refund Rate – Percentage of refunded orders.
4. Delivery-Time Consistency – Variation in delivery times.

## 5. Restaurant Rankings

Restaurants were ranked based on order volume.

- Top 10 restaurants were identified.
- Bottom 10 restaurants were identified.
- Complete restaurant performance scorecard was generated for all 60 restaurants.

## 6. Data Visualisation

Four charts were generated:

- Top 10 restaurants by order volume.
- Monthly average rating trend.
- Top 10 restaurants by refund rate.
- Top 10 restaurants by delivery-time inconsistency.

## 7. Business Insights

The analysis identified differences in restaurant order volume, customer ratings, refund rates and delivery performance.

The results can help the business identify restaurants that need operational improvements and restaurants performing well.

## 8. Automation and Reporting

Python automation was implemented to generate a weekly Excel report.

The report includes:
- Restaurant Scorecard
- Monthly Ratings
- Charts
- Business Insights

Excel formatting includes styled headers, conditional formatting, filters and frozen header rows.

## 9. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL
- Microsoft Excel
- Visual Studio Code

## 10. Conclusion

The project successfully developed a restaurant performance scorecard covering 60 restaurants and 24,000 orders. It provides KPI analysis, restaurant rankings, visualisations and an automated Excel reporting process to support business decision-making.