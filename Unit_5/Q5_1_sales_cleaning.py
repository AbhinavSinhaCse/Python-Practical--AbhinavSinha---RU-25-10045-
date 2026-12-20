# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning and Aggregation

import pandas as pd
import numpy as np

data = {
    "Order_ID": range(101, 117),
    "Date": ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04",
             "2026-12-05", "2026-12-06", "2026-12-07", "2026-12-08",
             "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12",
             "2026-12-13", "2026-12-14", "2026-12-15", "2026-12-16"],
    "Region": ["East", "West", "North", "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East", "West", "North", "South"],
    "Category": ["Food", "Clothes", "Food", "Electronics", "Clothes", "Food",
                 "Electronics", "Food", "Food", "Clothes", "Food", "Electronics",
                 "Clothes", "Food", "Electronics", "Food"],
    "Product": ["Rice", "Shirt", "Wheat", "Phone", "Jeans", "Oil", "TV", "Sugar",
                "Tea", "Shoes", "Flour", "Laptop", "Jacket", "Salt", "Radio", "Oil"],
    "Units_Sold": [10, 5, np.nan, 2, 4, 8, 1, 6, 7, np.nan, 9, 1, 3, 5, 2, 8],
    "Unit_Price": [50, 700, 40, 12000, 900, 150, 15000, 45,
                   200, 1200, 55, 50000, 1500, 30, 2500, 150]
}

df = pd.DataFrame(data)
# Add two duplicate rows as required
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df)

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Series arithmetic creates the Total_Sales column
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n--- CLEANED DATA ---")
print(df)
print("\nRows using loc:")
print(df.loc[df["Region"] == "East", ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst five rows using iloc:")
print(df.iloc[:5])

print("\n--- SUMMARY BY REGION ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- SUMMARY BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())
