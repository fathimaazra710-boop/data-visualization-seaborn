# Import Libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

#load dataset
df = pd.read_csv("sales_data.csv")

# Convert Date Column
df["Date"] = pd.to_datetime(df["Date"])
print("\nDataset Shape:")
print(df.shape)

print("\nDataset Columns:")
print(df.columns)

#set dashboard theme
sns.set_theme(
    style="whitegrid",
    palette="Set2"
)

#calculation KPI
total_sales = df["Total_Sales"].sum()
total_orders = len(df)
total_customers = df["Customer_ID"].nunique()

print("\n========== KPI ==========")
print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)

#chart - sales distribution histogram
plt.figure(figsize=(8,5))

sns.histplot(
    df["Total_Sales"],
    bins=15,
    kde=True
)

plt.title("Sales Distribution")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")

plt.savefig(
    "visualization/histogram.png"
)

plt.show()

# chart 2- product performance barchart
product_sales = (
    df.groupby("Product")["Total_Sales"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(8,5))

sns.barplot(
    data=product_sales,
    x="Product",
    y="Total_Sales"
)

plt.title("Product Performance")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.savefig(
    "visualization/product_performance.png"
)

plt.show()
# chart 3-  box plot

plt.figure(figsize=(8,5))

sns.boxplot(
    x="Product",
    y="Total_Sales",
    data=df
)

plt.title("Sales Distribution by Product")

plt.savefig(
    "visualization/boxplot.png"
)

plt.show()
#chart 4-plt.figure(figsize=(8,5))

sns.violinplot(
    x="Product",
    y="Total_Sales",
    data=df
)

plt.title("Sales Density by Product")

plt.savefig(
    "visualization/violinplot.png"
)

plt.show()

#statistical summary

print("\nStatistical Summary")
print(df["Total_Sales"].describe())

# CHART 5 - CORRELATION HEATMAP

corr = df.corr(
    numeric_only=True
)

plt.figure(figsize=(8,6))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.savefig(
    "visualization/heatmap.png"
)

plt.show()

#CHART 6 - CUSTOMER SEGMENTATION

customer_sales = (
    df.groupby("Customer_ID")["Total_Sales"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(8,5))

sns.scatterplot(
    data=customer_sales,
    x="Customer_ID",
    y="Total_Sales"
)

plt.title("Customer Segmentation")

plt.savefig(
    "visualization/customer_segmentation.png"
)

plt.show()

# CHART 7 - REGION ANALYSIS

region_sales = (
    df.groupby("Region")["Total_Sales"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(8,5))

sns.barplot(
    data=region_sales,
    x="Region",
    y="Total_Sales"
)

plt.title("Region Sales Performance")

plt.savefig(
    "visualization/region_sales.png"
)

plt.show()

# SALES TREND ANALYSIS

daily_sales = (
    df.groupby("Date")["Total_Sales"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(10,5))

sns.lineplot(
    data=daily_sales,
    x="Date",
    y="Total_Sales",
    marker="o"
)

plt.title("Sales Trend Over Time")

plt.savefig(
    "visualization/sales_trend.png"
)

plt.show()

# multiplot dashboard

fig, axes = plt.subplots(
    2,
    2,
    figsize=(14,10)
)

# Histogram
sns.histplot(
    df["Total_Sales"],
    kde=True,
    ax=axes[0,0]
)

axes[0,0].set_title(
    "Sales Distribution"
)

# Box Plot
sns.boxplot(
    y=df["Total_Sales"],
    ax=axes[0,1]
)
axes[0,1].set_title(
    "Sales Outliers"
)

# Heatmap
sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    ax=axes[1,0]
)

axes[1,0].set_title(
    "Correlation Heatmap"
)

# Scatter Plot
sns.scatterplot(
    data=df,
    x="Quantity",
    y="Total_Sales",
    ax=axes[1,1]
)

axes[1,1].set_title(
    "Quantity vs Sales"
)

plt.tight_layout()

plt.savefig(
    "visualization/dashboard.png"
)

plt.show()

# PLOTLY INTERACTIVE VISUALIZATIONS

# Interactive Sales Trend

fig = px.line(
    daily_sales,
    x="Date",
    y="Total_Sales",
    title="Interactive Sales Trend"
)

fig.show()

# Interactive Product Performance

fig = px.bar(
    product_sales,
    x="Product",
    y="Total_Sales",
    color="Product",
    hover_data=["Total_Sales"],
     title="Interactive Customer Segmentation"
)

fig.show()

# Interactive Region Analysis

fig = px.pie(
    region_sales,
    names="Region",
    values="Total_Sales",
    title="Region Contribution"
)

fig.show()

print("\nDashboard Project Completed Successfully!")

