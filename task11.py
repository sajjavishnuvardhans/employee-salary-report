import pandas as pd

# 1. Load
df = pd.read_csv("orders.csv")
print("Original Data:")
print(df)

# 2. Find Missing and Duplicates
print("\n----- MISSING VALUES -----")
print(df.isna().sum())
# Expected: amount 1

print("\n----- DUPLICATES -----")
print("Duplicates:", df.duplicated().sum())
# Expected: 1
print(df[df.duplicated()])

# 3. Remove duplicate row FIRST
df = df.drop_duplicates()
print("\n----- AFTER DROP DUPLICATES -----")
print(df)

# 4. Make amount numeric
df["amount"] = pd.to_numeric(df["amount"])

# 5. Fill missing amount with median
# Median of [500,700,300,900] = 600.0
median_val = df["amount"].median()
print(f"\nMedian used: {median_val}")

df["amount"] = df["amount"].fillna(median_val)
print("\n----- AFTER FILLNA -----")
print(df)

# 6. Make sure types: amount numeric, order_id string
df["order_id"] = df["order_id"].astype(str)
print("\n----- DATA TYPES -----")
print(df.dtypes)

# 7. GroupBy Aggregation
print("\n----- GROUPBY RESULT -----")
result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
).reset_index()

print(result)