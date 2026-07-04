
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# # --------------------------------------------
# # Load Dataset
# # --------------------------------------------

df = pd.read_csv("advanced_sales_dataset_500.csv")

# print("="*50)
# print("First 5 Rows")
# print(df.head())

# print("="*50)
# print("Dataset Shape")
# print(df.shape)

# print("="*50)
# print("Column Information")
# print(df.info())

# print("="*50)
# print("Missing Values")
# print(df.isnull().sum())

# print("="*50)
# print("Duplicate Rows")
# print(df.duplicated().sum())

# print("="*50)
# print("Statistical Summary")
# print(df.describe())

# # Data Type Conversion

df["Date"] = pd.to_datetime(df["Date"])


# # Feature Engineering

df["Month"] = df["Date"].dt.month_name()
df["Year"] = df["Date"].dt.year

# # --------------------------------------------
# # Total Sales & Profit
# # --------------------------------------------

# print("\nTotal Sales :", df["Sales"].sum())
# print("Total Profit:", df["Profit"].sum())

# # --------------------------------------------
# # Region Wise Sales
# # --------------------------------------------

# print("\nRegion Wise Sales")
# print(df.groupby("Region")["Sales"].sum())

# # --------------------------------------------
# # Category Wise Sales
# # --------------------------------------------

# print("\nCategory Wise Sales")
# print(df.groupby("Category")["Sales"].sum())

# # --------------------------------------------
# # Product Wise Profit
# # --------------------------------------------

# print("\nTop 10 Products by Profit")

# print(
#     df.groupby("Product")["Profit"]
#     .sum()
#     .sort_values(ascending=False)
#     .head(10)
# )

# # --------------------------------------------
# # Payment Method Distribution
# # --------------------------------------------

# print("\nPayment Method Count")

# print(df["PaymentMethod"].value_counts())

# # --------------------------------------------
# # Shipping Mode Distribution
# # --------------------------------------------

# print("\nShipping Mode Count")

# print(df["ShippingMode"].value_counts())

# # --------------------------------------------
# # Average Rating
# # --------------------------------------------

# print("\nAverage Rating")

# print(df["Rating"].mean())

# # --------------------------------------------
# # Return Analysis
# # --------------------------------------------

# print("\nReturned Products")

# print(df["Returned"].value_counts())

# # --------------------------------------------
# # Correlation Matrix
# # --------------------------------------------

# corr = df.select_dtypes(include=np.number).corr()

# plt.figure(figsize=(10,6))
# sns.heatmap(corr, annot=True, cmap="coolwarm")
# plt.title("Correlation Matrix")
# plt.show()

# # --------------------------------------------
# # Histogram
# # --------------------------------------------

# plt.figure(figsize=(8,5))
# sns.histplot(df["Sales"], kde=True)
# plt.title("Sales Distribution")
# plt.show()

# # --------------------------------------------
# # Boxplot
# # --------------------------------------------

# plt.figure(figsize=(8,5))
# sns.boxplot(data=df, x="Category", y="Sales")
# plt.xticks(rotation=20)
# plt.title("Sales by Category")
# plt.show()

# # --------------------------------------------
# # Violin Plot
# # --------------------------------------------

# plt.figure(figsize=(8,5))
# sns.violinplot(data=df, x="Category", y="Profit")
# plt.xticks(rotation=20)
# plt.title("Profit Distribution")
# plt.show()

# # --------------------------------------------
# # Scatter Plot
# # --------------------------------------------

# plt.figure(figsize=(8,6))
# sns.scatterplot(data=df,x="Sales",y="Profit",hue="Category",size="Quantity")
# plt.title("Sales vs Profit")
# plt.show()

# # --------------------------------------------
# # Pair Plot
# # --------------------------------------------

# sns.pairplot(df[["Sales","Profit","Quantity","Discount","Rating"]])
# plt.show()

# # --------------------------------------------
# # Count Plot
# # --------------------------------------------

# plt.figure(figsize=(8,5))
# sns.countplot(data=df, x="Region")
# plt.title("Orders by Region")
# plt.show()

# # --------------------------------------------
# # Sales by Payment Method
# # --------------------------------------------

# plt.figure(figsize=(8,5))
# sns.barplot(data=df,x="PaymentMethod",y="Sales",estimator=np.mean)
# plt.title("Average Sales by Payment Method")
# plt.show()

# # --------------------------------------------
# # Monthly Sales Trend
# # --------------------------------------------

# monthly_sales = (
#     df.groupby("Month")["Sales"]
#     .sum()
# )

# month_order = [
#     "January","February","March","April",
#     "May","June","July","August",
#     "September","October","November","December"
# ]

# monthly_sales = monthly_sales.reindex(month_order)

# plt.figure(figsize=(10,5))
# sns.lineplot(
#     x=monthly_sales.index,
#     y=monthly_sales.values,
#     marker="o"
# )

# plt.xticks(rotation=45)
# plt.title("Monthly Sales")
# plt.show()

# # --------------------------------------------
# # Top 10 Products
# # --------------------------------------------

# top_products = (
#     df.groupby("Product")["Sales"]
#     .sum()
#     .sort_values(ascending=False)
#     .head(10)
# )

# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=top_products.values,
#     y=top_products.index
# )

# plt.title("Top 10 Products")
# plt.show()

# # --------------------------------------------
# # City Wise Sales
# # --------------------------------------------

# city_sales = (
#     df.groupby("City")["Sales"]
#     .sum()
#     .sort_values(ascending=False)
# )

# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=city_sales.index,
#     y=city_sales.values
# )

# plt.xticks(rotation=45)
# plt.title("City Wise Sales")
# plt.show()

# # --------------------------------------------
# # Pivot Table
# # --------------------------------------------

# pivot = pd.pivot_table(
#     df,
#     values="Sales",
#     index="Region",
#     columns="Category",
#     aggfunc="sum"
# )

# print("\nPivot Table")

# print(pivot)

# # --------------------------------------------
# # Export Summary
# # --------------------------------------------

# summary = df.groupby("Category").agg(
#     TotalSales=("Sales","sum"),
#     TotalProfit=("Profit","sum"),
#     AvgRating=("Rating","mean"),
#     TotalOrders=("OrderID","count")
# )

# summary.to_csv("category_summary.csv")
# print(summary)







