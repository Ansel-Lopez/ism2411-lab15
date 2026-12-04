import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Exercise 1 ---
# Which region generates the most revenue?

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])

print(df.groupby('region')['revenue'].sum().reset_index())    

df['month'] = df['order_date'].dt.month

by_region = df.groupby('region').agg({'revenue': 'sum', 'order_id': 'count'}).reset_index()

by_region['aov'] = by_region['revenue'] / by_region['order_id'] #calculates average order value (aov)

print(by_region.sort_values('aov', ascending=False))

#bar chart, histogram, line chart, scatter plot

by_region = (df.groupby('region')['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False))

print(by_region)
# by_region.plot()

plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
#use seaborn or matplotlib

# --- Exercise 2 ---
# Which month generates the most revenue?

df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

print(monthly)

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="blue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

average = monthly["revenue"].mean()
peak = monthly["revenue"].max()
percentage = ((peak - average) / average) * 100

print("Average monthly revenue:", average)
print("Highest monthly revenue:", peak)
print("Percentage above average:", percentage)

# December generated the highest revenue of $199,684.11,
# which was 26.48% above the average monthly revenue.

# --- Exercise 3 ---
# How are order values distributed?

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="green", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

print("Mean order size:", df["revenue"].mean())
print("Median order size:", df["revenue"].median())

# The distribution is right-skewed, so the median of $144.99
# is a better representation of a typical order than the
# mean of $409.32 because large orders increase the mean.

# --- Exercise 4 ---
# Which product category generates the most revenue?

# A bar chart is appropriate because it compares
# total revenue across different product categories.

cat_revenue = (df.groupby("product_category")["revenue"]
               .sum()
               .reset_index()
               .sort_values("revenue", ascending=False))

print(cat_revenue)

plt.figure(figsize=(10, 5))
sns.barplot(data=cat_revenue, x="product_category", y="revenue", color="orange")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

# --- Exercise 5: Seaborn version ---
# I replaced the Matplotlib bar chart in Exercise 1
# with a Seaborn bar chart. Seaborn allows me to use
# the DataFrame and column names directly.

# --- Exercise 6 ---

by_region = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region)

print(by_region.sort_values("order_id", ascending=False))
print(by_region.sort_values("aov", ascending=False))

# The South region has the most orders with 1,465 orders.
# The North region has the highest average order value of $454.00.

# --- Exercise 7 ---
# Each chart has a section heading, business question,
# title, axis labels, and a saved PNG file.

# --- Self-Assessment ---

# 1. The four charts have clear titles, axis labels, and
#    appropriate chart types. These features make it easy
#    for someone unfamiliar with the dataset to understand
#    the main findings.

# 2. The South region generated the highest total revenue
#    of $605,454.95, which was 28.61% above the regional average.

#    December generated the highest monthly revenue of
#    $199,684.11, which was 26.48% above the monthly average.

#    The mean order size was $409.32, while the median was
#    $144.99. The distribution is right-skewed, making the
#    median a better representation of a typical order.

# 3. The most challenging parts were calculating the percentage
#    above average and interpreting the order size distribution.
#    This lab helped me understand how to group data, create
#    charts, and communicate business findings.