import pandas as pd


df = pd.read_csv("employees.csv")
print("Full Data:")
print(df)


print("\n----- HEAD -----")
print(df.head())

print("\n----- INFO -----")
print(df.info())

print("\n----- DESCRIBE -----")
print(df.describe())

# What they show - for your answer / viva:
# head() -> shows first 5 rows, to quickly check data
# info() -> shows total rows, columns, data types, null values
# describe() -> shows count, mean, min, max salary etc for numeric columns

# 3. Select columns
print("\n----- NAME COLUMN -----")
print(df["name"])

print("\n----- NAME + SALARY -----")
print(df[["name", "salary"]])

# 4. loc and iloc
print("\n----- CHENNAI EMPLOYEES (loc) -----")
chennai = df.loc[df["city"] == "Chennai", "name"]
print(chennai.tolist())
print("Chennai:", ", ".join(chennai))

print("\n----- SLICE iloc[0:3, 1:3] -----")
print(df.iloc[0:3, 1:3])  # first 3 rows, columns 1 to 2 (name, department)

# 5. Filtering
print("\n----- SALARY ABOVE 50000 -----")
high_salary = df[df["salary"] > 50000]
print(high_salary)
print(f"Salary above 50000: {len(high_salary)} employees")

print("\n----- IT DEPARTMENT -----")
it_emp = df[df["department"] == "IT"]
print(it_emp[["name", "department"]])
print("IT department:", ", ".join(it_emp["name"]))
print(f"IT count: {len(it_emp)}")