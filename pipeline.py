import pandas as pd
import sqlite3
from datetime import datetime
import os

# =====================================
# DATA ENGINEERING PIPELINE
# =====================================

print("=" * 60)
print("        DATA ENGINEERING PIPELINE")
print("=" * 60)

# -------------------------------------
# STEP 1: Create Sample Dataset
# -------------------------------------

if not os.path.exists("sales_data.csv"):

    sample_data = {
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"],
        "Price": [50000, 500, 1200, 15000, 2500],
        "Quantity": [2, 10, 5, 3, 8]
    }

    df = pd.DataFrame(sample_data)
    df.to_csv("sales_data.csv", index=False)

    print("Sample CSV file created.\n")

# -------------------------------------
# STEP 2: EXTRACT
# -------------------------------------

print("STEP 1 : Extracting Data")

df = pd.read_csv("sales_data.csv")

print(df)

# -------------------------------------
# STEP 3: TRANSFORM
# -------------------------------------

print("\nSTEP 2 : Transforming Data")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df = df.fillna(0)

# Add Total Sales column
df["Total_Sales"] = df["Price"] * df["Quantity"]

# Add GST (18%)
df["GST"] = df["Total_Sales"] * 0.18

# Add Net Amount
df["Net_Amount"] = df["Total_Sales"] + df["GST"]

# Add Processing Time
df["Processed_Time"] = datetime.now()

print(df)

# -------------------------------------
# STEP 4: LOAD
# -------------------------------------

print("\nSTEP 3 : Loading Data into SQLite")

connection = sqlite3.connect("sales_database.db")

df.to_sql(
    "Sales_Report",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

print("\nData successfully loaded into SQLite Database.")

# -------------------------------------
# STEP 5: REPORT
# -------------------------------------

print("\nGenerating Report...")

print("\nTotal Products :", len(df))
print("Total Revenue :", df["Net_Amount"].sum())

highest = df.loc[df["Net_Amount"].idxmax()]

print("\nHighest Selling Product")
print("----------------------------")
print("Product :", highest["Product"])
print("Revenue :", highest["Net_Amount"])

print("\nPipeline Executed Successfully.")

print("=" * 60)
