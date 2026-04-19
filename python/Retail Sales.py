import pandas as pd
import matplotlib.pyplot as plt

data = {
    "order_id":   [1001, 1002, 1003, 1004, 1005],
    "order_date": ["2025-01-10", "2025-01-11", "2025-01-11", "2025-01-12", "2025-01-13"],
    "city":       ["Pune", "Mumbai", "Pune", "Nagpur", "Mumbai"],
    "product":    ["Laptop", "Mobile", "Headphones", "Keyboard", "Laptop"],
    "category":   ["Electronics", "Electronics", "Accessories", "Accessories", "Electronics"],
    "quantity":   [2, 3, 5, 4, 1],
    "price":      [50000, 20000, 2000, 1500, 50000],
}
df = pd.DataFrame(data)
df["order_date"] = pd.to_datetime(df["order_date"])

print("First few rows of the dataset:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nDescriptive Statistics:")
print(df.describe())

df["total_sales"] = df["quantity"] * df["price"]

print("\nDataFrame with total_sales column:")
print(df[["order_id", "product", "quantity", "price", "total_sales"]])

total_revenue = df["total_sales"].sum()
print(f"\nTotal Revenue: ₹{total_revenue:,.0f}")

product_qty = df.groupby("product")["quantity"].sum()
most_sold_product = product_qty.idxmax()
most_sold_qty = product_qty.max()

print(f"\nMost Sold Product: {most_sold_product} ({most_sold_qty} units)")

city_sales = df.groupby("city")["total_sales"].sum().reset_index()
city_sales.columns = ["City", "Total Sales (₹)"]

print("\nSales by City:")
print(city_sales.to_string(index=False))

print("\nSummary Statistics by Product:")
summary = df.groupby("product")["total_sales"].agg(["sum", "mean", "count"])
summary.columns = ["Total Sales", "Avg Sales", "Orders"]
print(summary)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
})

COLORS = ["#6C5CE7", "#00B894", "#FDCB6E", "#E17055", "#0984E3"]
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle("Retail Store Sales Analysis", fontsize=16, fontweight="bold")

product_sales = df.groupby("product")["total_sales"].sum().sort_values(ascending=False)
bars = axes[0].bar(product_sales.index, product_sales.values,
                   color=COLORS[:len(product_sales)], edgecolor="white")
axes[0].set_title("Product vs Total Sales", fontweight="bold")
axes[0].set_xlabel("Product")
axes[0].set_ylabel("Total Sales (₹)")
axes[0].tick_params(axis="x", rotation=15)
for bar, val in zip(bars, product_sales.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
                 f"₹{val/1000:.0f}K", ha="center", va="bottom", fontsize=9, fontweight="bold")

cat_sales = df.groupby("category")["total_sales"].sum()
axes[1].pie(cat_sales.values, labels=cat_sales.index, autopct="%1.1f%%",
            colors=["#6C5CE7", "#00B894"],
            wedgeprops={"edgecolor": "white", "linewidth": 2},
            startangle=140)
axes[1].set_title("Category Sales Distribution", fontweight="bold")

date_sales = df.groupby("order_date")["total_sales"].sum()
axes[2].plot(date_sales.index, date_sales.values, marker="o", color="#6C5CE7",
             linewidth=2.5, markersize=8, markerfacecolor="white", markeredgewidth=2)
axes[2].fill_between(date_sales.index, date_sales.values, alpha=0.15, color="#6C5CE7")
axes[2].set_title("Sales Trend by Date", fontweight="bold")
axes[2].set_xlabel("Date")
axes[2].set_ylabel("Total Sales (₹)")
axes[2].tick_params(axis="x", rotation=15)
for x, y in zip(date_sales.index, date_sales.values):
    axes[2].annotate(f"₹{y/1000:.0f}K", (x, y),
                     textcoords="offset points", xytext=(0, 10),
                     ha="center", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("charts.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nAll visualizations saved to charts.png")
