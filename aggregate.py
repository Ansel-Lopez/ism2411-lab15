import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Exercise 1 ---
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
plt.bar(by_region["region"], by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
#use seaborn or matplotlib