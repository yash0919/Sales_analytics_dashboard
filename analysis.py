import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Paths
BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "Sales_Data.csv"
REPORTS = BASE / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)

# Load
df = pd.read_csv(DATA, parse_dates=["Date"])

# Feature engineering
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# --- Summary tables ---
sales_by_region = df.groupby("Region", as_index=False)["SalesAmount"].sum().sort_values("SalesAmount", ascending=False)
top_products = df.groupby("Product", as_index=False)["SalesAmount"].sum().sort_values("SalesAmount", ascending=False).head(5)
monthly_sales = df.groupby("Month", as_index=False)["SalesAmount"].sum().sort_values("Month")
repeat_customers = (df.groupby("CustomerID", as_index=False)["OrderID"]
                      .count()
                      .rename(columns={"OrderID":"Orders"}))
repeat_customers = repeat_customers[repeat_customers["Orders"] > 5]

# Save tables
sales_by_region.to_csv(REPORTS / "sales_by_region.csv", index=False)
top_products.to_csv(REPORTS / "top_products.csv", index=False)
monthly_sales.to_csv(REPORTS / "monthly_sales.csv", index=False)
repeat_customers.to_csv(REPORTS / "repeat_customers.csv", index=False)

# --- Plots (each in its own figure; no explicit colors) ---
plt.figure(figsize=(6,4))
plt.bar(sales_by_region["Region"], sales_by_region["SalesAmount"])
plt.title("Total Sales by Region")
plt.xlabel("Region"); plt.ylabel("Sales Amount")
plt.tight_layout()
plt.savefig(REPORTS / "sales_by_region.png", dpi=200)
plt.close()

plt.figure(figsize=(6,4))
plt.bar(top_products["Product"], top_products["SalesAmount"])
plt.title("Top 5 Products by Revenue")
plt.xlabel("Product"); plt.ylabel("Sales Amount")
plt.tight_layout()
plt.savefig(REPORTS / "top_products.png", dpi=200)
plt.close()

plt.figure(figsize=(8,4))
plt.plot(monthly_sales["Month"], monthly_sales["SalesAmount"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month"); plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(REPORTS / "monthly_sales_trend.png", dpi=200)
plt.close()

print("Analysis complete. Reports saved to:", REPORTS)