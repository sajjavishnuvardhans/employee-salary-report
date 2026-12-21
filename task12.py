import pandas as pd

# 1. Load and CLEAN orders (same as Task-11)
orders = pd.read_csv("orders.csv")
orders = orders.drop_duplicates()
orders["amount"] = pd.to_numeric(orders["amount"])
median_val = orders["amount"].median()
orders["amount"] = orders["amount"].fillna(median_val)
orders["order_id"] = orders["order_id"].astype(str)

print("Cleaned Orders:")
print(orders)

# 2. Load customers
customers = pd.read_csv("customers.csv")
print("\nCustomers:")
print(customers)

# 3. INNER JOIN - Only matching in BOTH
inner = pd.merge(orders, customers, on="customer_id", how="inner")
print("\n----- INNER JOIN -----")
print(inner)
print(f"Inner join rows: {len(inner)}") # Expected: 4, customer 104 dropped

# 4. LEFT JOIN - All customers, even if no order
left = pd.merge(customers, orders, on="customer_id", how="left")
print("\n----- LEFT JOIN (from customers) -----")
print(left)
print("\nCustomers with NO orders:")
no_orders = left[left["order_id"].isna()]
print(no_orders[["customer_id","customer_name","city"]]) # Expected: Divya

# 5. OUTER JOIN - All from BOTH sides
outer = pd.merge(orders, customers, on="customer_id", how="outer")
print("\n----- OUTER JOIN -----")
print(outer)
print("\nOrder without customer record:")
no_customer = outer[outer["customer_name"].isna()]
print(no_customer) # Expected: customer_id 104