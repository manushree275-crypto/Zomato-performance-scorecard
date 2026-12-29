
import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.drawing.image import Image

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load scorecard
df = pd.read_csv(OUTPUT_DIR / "restaurant_scorecard.csv")

# Create Excel report
report_path = OUTPUT_DIR / "weekly_restaurant_report.xlsx"

with pd.ExcelWriter(report_path, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Restaurant Scorecard", index=False)

    # Add monthly rating data
    orders = pd.read_csv(OUTPUT_DIR / "cleaned_orders.csv")
    orders["order_date"] = pd.to_datetime(orders["order_date"])

    monthly = (
        orders.dropna(subset=["rating"])
        .groupby(orders["order_date"].dt.to_period("M"))["rating"]
        .mean()
        .reset_index()
    )
    monthly["order_date"] = monthly["order_date"].astype(str)
    monthly.columns = ["Month", "Average Rating"]
    monthly.to_excel(writer, sheet_name="Monthly Ratings", index=False)

# Format workbook
workbook = load_workbook(report_path)
sheet = workbook["Restaurant Scorecard"]

# Format headers
for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )
    cell.alignment = Alignment(horizontal="center")

# Adjust column widths
for column in sheet.columns:
    max_length = max(
        len(str(cell.value)) if cell.value is not None else 0
        for cell in column
    )
    sheet.column_dimensions[column[0].column_letter].width = max_length + 3

# Highlight order volume
order_column = None
for cell in sheet[1]:
    if cell.value == "total_orders":
        order_column = cell.column_letter

if order_column:
    sheet.conditional_formatting.add(
        f"{order_column}2:{order_column}{sheet.max_row}",
        ColorScaleRule(
            start_type="min",
            start_color="F8696B",
            mid_type="percentile",
            mid_value=50,
            mid_color="FFEB84",
            end_type="max",
            end_color="63BE7B"
        )
    )

# Freeze header row and enable filters
sheet.freeze_panes = "A2"
sheet.auto_filter.ref = sheet.dimensions

# Add chart images
chart_sheet = workbook.create_sheet("Charts")

chart_files = [
    "top_10_order_volume.png",
    "monthly_rating_trend.png",
    "top_10_refund_rates.png",
    "top_10_delivery_inconsistency.png"
]

positions = ["A1", "J1", "A25", "J25"]

for chart_file, position in zip(chart_files, positions):
    chart_path = OUTPUT_DIR / chart_file

    if chart_path.exists():
        img = Image(str(chart_path))
        img.width = 480
        img.height = 300
        chart_sheet.add_image(img, position)

# Add insights
insights_path = OUTPUT_DIR / "business_insights.txt"

if insights_path.exists():
    insights_sheet = workbook.create_sheet("Business Insights")
    with open(insights_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        insights_sheet.append([line.strip()])

    insights_sheet.column_dimensions["A"].width = 100

workbook.save(report_path)

print("Weekly Excel report generated successfully!")
print("Report location:", report_path)
print("Restaurants included:", len(df))
print("Total orders:", df["total_orders"].sum())
