import pandas as pd
import matplotlib.pyplot as plt

# ── Load & Clean Data ──────────────────────────────────────────────────────────

import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_excel(os.path.join(BASE_DIR, "data", "ecommerce_sales.xlsx"))

print("Shape:", df.shape)
print("\nColumn types:")
df.info()
print("\nMissing values:")
print(df.isnull().sum())

# Remove rows with missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Create revenue column
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# ── Revenue Summary ────────────────────────────────────────────────────────────

total_revenue = df["Revenue"].sum()
print("\nTotal Revenue:", round(total_revenue, 2))

# ── Top 10 Products by Revenue ─────────────────────────────────────────────────

top_products = df.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products by Revenue:")
print(top_products)

plt.figure(figsize=(12, 6))
top_products.plot(kind="bar")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

# ── Revenue by Country ─────────────────────────────────────────────────────────

revenue_by_country = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)
print("\nRevenue by Country:")
print(revenue_by_country.head(10))

plt.figure(figsize=(12, 6))
revenue_by_country.head(10).plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("revenue_by_country.png")
plt.show()

# ── Monthly Revenue Trend ──────────────────────────────────────────────────────

df["Month"] = df["InvoiceDate"].dt.to_period("M")
monthly_revenue = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(12, 5))
monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("monthly_revenue_trend.png")
plt.show()

# ── Top 10 VIP Customers by Revenue ───────────────────────────────────────────

vip_customers = df.groupby("CustomerID")["Revenue"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 VIP Customers:")
print(vip_customers)

plt.figure(figsize=(10, 5))
vip_customers.plot(kind="bar")
plt.title("Top 10 Customers by Revenue")
plt.xlabel("Customer ID")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("vip_customers.png")
plt.show()

# ── Refund / Return Analysis ───────────────────────────────────────────────────

returns = df[df["Quantity"] < 0]
print("\nNumber of return transactions:", len(returns))

refund_revenue = returns["Revenue"].sum()
print("Total refund amount:", round(refund_revenue, 2))

refund_percentage = abs(refund_revenue) / total_revenue * 100
print("Refund percentage:", round(refund_percentage, 2), "%")