import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Load Dataset
# -----------------------------------
df = pd.read_excel("cleaned_dataset_2.xlsx")

print("="*60)
print("DATASET INFORMATION")
print("="*60)
print(df.info())

print("\nFirst 5 Rows:")
print(df.head())

# -----------------------------------
# Basic Statistics
# -----------------------------------
print("\n" + "="*60)
print("BASIC STATISTICS")
print("="*60)

numeric_cols = ["Quantity", "UnitPrice", "TotalPrice"]

for col in numeric_cols:
    print(f"\n{col}")
    print("Mean   :", round(df[col].mean(),2))
    print("Median :", df[col].median())
    print("Count  :", df[col].count())

print("\nDescriptive Statistics:")
print(df[numeric_cols].describe())

# -----------------------------------
# Product Trend
# -----------------------------------
print("\n" + "="*60)
print("PRODUCT SALES")
print("="*60)

product_sales = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
print(product_sales)

# -----------------------------------
# Payment Method Trend
# -----------------------------------
print("\n" + "="*60)
print("PAYMENT METHODS")
print("="*60)

payment = df["PaymentMethod"].value_counts()
print(payment)

# -----------------------------------
# Order Status Trend
# -----------------------------------
print("\n" + "="*60)
print("ORDER STATUS")
print("="*60)

status = df["OrderStatus"].value_counts()
print(status)

# -----------------------------------
# Monthly Sales Trend
# -----------------------------------
df["Date"] = pd.to_datetime(df["Date"])

monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["TotalPrice"].sum()

print("\nMonthly Sales")
print(monthly_sales)

# -----------------------------------
# Outlier Detection (IQR Method)
# -----------------------------------
print("\n" + "="*60)
print("OUTLIER DETECTION")
print("="*60)

Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["TotalPrice"] < lower) | (df["TotalPrice"] > upper)]

print("Number of Outliers :", len(outliers))

# -----------------------------------
# HISTOGRAM - Total Price
# -----------------------------------
plt.figure(figsize=(8,5))
plt.hist(df["TotalPrice"], bins=20)
plt.title("Distribution of Total Price")
plt.xlabel("Total Price")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# -----------------------------------
# HISTOGRAM - Quantity
# -----------------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Quantity"], bins=10)
plt.title("Distribution of Quantity")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# -----------------------------------
# BOX PLOT
# -----------------------------------
plt.figure(figsize=(6,5))
plt.boxplot(df["TotalPrice"])
plt.title("Box Plot of Total Price")
plt.ylabel("Total Price")
plt.show()

# -----------------------------------
# PRODUCT SALES BAR CHART
# -----------------------------------
plt.figure(figsize=(10,6))
product_sales.plot(kind="bar")
plt.title("Total Quantity Sold by Product")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------------
# PAYMENT METHOD BAR CHART
# -----------------------------------
plt.figure(figsize=(7,5))
payment.plot(kind="bar")
plt.title("Payment Methods")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()

# -----------------------------------
# MONTHLY SALES LINE CHART
# -----------------------------------
plt.figure(figsize=(10,5))
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()

# -----------------------------------
# KEY OBSERVATIONS
# -----------------------------------
print("\n" + "="*60)
print("KEY OBSERVATIONS")
print("="*60)

print(f"Total Orders: {len(df)}")

print(f"Average Order Value: {df['TotalPrice'].mean():.2f}")

print(f"Median Order Value: {df['TotalPrice'].median():.2f}")

print(f"Highest Selling Product: {product_sales.idxmax()}")

print(f"Most Used Payment Method: {payment.idxmax()}")

print(f"Most Common Order Status: {status.idxmax()}")

print(f"Total Outliers Detected: {len(outliers)}")

print("\nProject Completed Successfully!")