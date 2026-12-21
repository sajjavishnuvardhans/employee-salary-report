import pandas as pd
import numpy as np

# Load clean data from Task-1
df = pd.read_csv("clean_data.csv")
print("Columns:", list(df.columns))
print(f"Rows: {len(df)}\n")

# Auto-detect columns - so code won't error for your file
num_cols = df.select_dtypes(include=np.number).columns.tolist()
cat_cols = df.select_dtypes(include='object').columns.tolist()
print("Numeric columns:", num_cols)
print("Categorical columns:", cat_cols, "\n")

# --- 1. Summary Statistics ---
print("=== 1. SUMMARY STATISTICS (mean, median, min, max, std) ===")
summary = df[num_cols].agg(['mean','median','min','max','std']).round(2)
print(summary)

# --- 2. GroupBy().agg() to compare groups ---
print("\n=== 2. GROUPBY ===")
# Find department-like column
dept_col = next((c for c in df.columns if 'dept' in c.lower() or 'department' in c.lower()), cat_cols[0] if cat_cols else None)
city_col = next((c for c in df.columns if 'city' in c.lower()), None)
gender_col = next((c for c in df.columns if 'gender' in c.lower()), None)
salary_col = next((c for c in df.columns if 'salary' in c.lower() or 'pay' in c.lower() or 'income' in c.lower()), num_cols[0] if num_cols else None)

if dept_col and salary_col:
    print(f"\n-- By {dept_col} --")
    print(df.groupby(dept_col)[salary_col].agg(['count','mean','median','min','max']).round(2))

if city_col and salary_col:
    print(f"\n-- By {city_col} --")
    print(df.groupby(city_col)[salary_col].agg(['count','mean','median']).round(2))

if gender_col and salary_col:
    print(f"\n-- By {gender_col} --")
    print(df.groupby(gender_col)[salary_col].agg(['count','mean','median']).round(2))

# --- 3. Correlation ---
print("\n=== 3. CORRELATION ===")
corr = df[num_cols].corr(numeric_only=True)
print(corr.round(2))

# Top 3 relationships
print("\nTop 3 Correlations:")
pairs = []
for i in range(len(corr.columns)):
    for j in range(i+1, len(corr.columns)):
        pairs.append((corr.columns[i], corr.columns[j], corr.iloc[i,j]))
pairs = sorted(pairs, key=lambda x: abs(x[2]), reverse=True)
for a,b,val in pairs[:3]:
    print(f"{a} vs {b} = {val:.2f}")

# --- 4. Merge second table (department budget) ---
print("\n=== 4. MERGE ===")
# Create small second table - department budget
budget_data = {
    dept_col: df[dept_col].unique().tolist() if dept_col else [],
}
# Give dummy budget - change numbers if mam gave real budget
import random
budget_data['budget'] = [500000, 400000, 600000, 300000, 450000][:len(budget_data[dept_col])]
budget_df = pd.DataFrame(budget_data)
print(budget_df)

merged = pd.merge(df, budget_df, on=dept_col, how='left')
print(f"\nMerged rows: {len(merged)}")
print(merged.head())
merged.to_csv("merged_data.csv", index=False)

# --- 5. Answer 3 Business Questions with numbers ---
print("\n=== 5. BUSINESS QUESTIONS - ANSWERS ===")
if dept_col and salary_col:
    top_dept = df.groupby(dept_col)[salary_col].mean().idxmax()
    top_val = df.groupby(dept_col)[salary_col].mean().max()
    print(f"Q1. Which department has highest average salary? Ans: {top_dept} - Rs.{top_val:.2f}")

if city_col:
    top_city = df[city_col].value_counts().idxmax()
    top_count = df[city_col].value_counts().max()
    print(f"Q2. Which city has most employees? Ans: {top_city} - {top_count} employees")

if gender_col and salary_col:
    gender_avg = df.groupby(gender_col)[salary_col].mean()
    print(f"Q3. Is there a gender pay gap? Ans: {gender_avg.to_dict()}")

print("\nDone - Task 2 Complete")