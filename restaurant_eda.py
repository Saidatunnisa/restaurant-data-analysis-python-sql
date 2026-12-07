import pandas as pd
import numpy as np

# 1. Load Raw Dataset
df = pd.read_csv("restaurants_raw.csv")

# 2. Remove Duplicate Restaurant Entries
df = df.drop_duplicates(subset=["restaurant_id", "restaurant_name", "city"])

# 3. Clean Rating Column (e.g., "4.2/5" -> 4.2) & Median Imputation
df["rating"] = df["rating"].astype(str).str.split("/").str[0]
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["rating"] = df["rating"].fillna(df["rating"].median())

# 4. Clean Avg Cost Column (remove '₹' and ',') & Median Imputation
df["avg_cost"] = df["avg_cost"].astype(str).str.replace("₹", "").str.replace(",", "")
df["avg_cost"] = pd.to_numeric(df["avg_cost"], errors="coerce")
df["avg_cost"] = df["avg_cost"].fillna(df["avg_cost"].median())

# 5. Clean Delivery Time Column (e.g., "35 mins" -> 35) & Median Imputation
df["delivery_time_mins"] = df["delivery_time"].astype(str).str.replace(" mins", "")
df["delivery_time_mins"] = pd.to_numeric(df["delivery_time_mins"], errors="coerce")
df["delivery_time_mins"] = df["delivery_time_mins"].fillna(df["delivery_time_mins"].median())

# 6. Segment Restaurants into Price Tiers using NumPy
conditions = [
    df["avg_cost"] < 300,
    (df["avg_cost"] >= 300) & (df["avg_cost"] <= 700),
    df["avg_cost"] > 700
]
choices = ["Budget", "Mid-Range", "Premium"]
df["price_tier"] = np.select(conditions, choices, default="Mid-Range")

# 7. Exploratory Data Analysis (EDA)
# A. Correlation between price, rating, and delivery time
print("Correlation Matrix:")
print(df[["avg_cost", "rating", "delivery_time_mins"]].corr())

# B. Delivery time impact check (<= 40 mins vs > 40 mins)
df["delivery_speed"] = np.where(df["delivery_time_mins"] > 40, "Delayed (>40m)", "On-Time (<=40m)")
print("\nAverage Rating by Delivery Speed:")
print(df.groupby("delivery_speed")["rating"].mean())

# C. Summary by Price Tier
print("\nSummary by Price Tier:")
print(df.groupby("price_tier")[["avg_cost", "rating"]].mean())

# 8. Export Cleaned Data for SQL Querying
df.to_csv("restaurants_cleaned.csv", index=False)
