# Sample project code: completed orders in 2025 and their line revenue.
# Replace this file with the code from your own project.
import pandas as pd

orders = pd.read_csv("orders.csv", parse_dates=["order_date"])
order_items = pd.read_csv("order_items.csv")

# Completed orders are delivered or shipped; keep those placed in 2025.
completed_2025 = orders[
    orders["order_status"].isin(["delivered", "shipped"])
    & (orders["order_date"].dt.year == 2025)
]
print(len(orders), "orders before the filter")
print(len(completed_2025), "completed orders in 2025")

# Line revenue: after line discounts, before shipping.
lines = order_items[order_items["order_id"].isin(completed_2025["order_id"])]
print(round(lines["gross_revenue"].sum() / 100000, 2), "lakh rupees of line revenue")
