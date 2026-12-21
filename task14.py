import pandas as pd
import numpy as np

# 1. Load
df = pd.read_csv("employees.csv")

print("=== BEFORE ===")
print(f"Rows: {len(df)}")
print(f"Missing values: {df.isnull().sum().sum()}")
print(f"Duplicates: {df.duplicated().sum()}")
print(df.dtypes)
print(df.head())

# Save before counts for summary table
before_rows = len(df)
before_missing = int(df.isnull().sum().sum())
before_dup = int(df.duplicated().sum())

# 2. Remove duplicates
df = df.drop_duplicates()
# Reason: duplicate rows will give wrong count/average

# 3. Fix data types - auto fix
for col in df.columns:
    # If column looks like date, convert to date
    if 'date' in col.lower() or 'join' in col.lower() or 'dob' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce')
    # If column looks like number but stored as text, convert
    elif df[col].dtype == 'object':
        try:
            converted = pd.to_numeric(df[col].astype(str).str.replace(',',''), errors='coerce')
            # Only convert if most values are numbers
            if converted.notna().sum() > len(df)*0.7:
                df[col] = converted
        except:
            pass

# 4. Standardise text - trim + title case
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].astype(str).str.strip().str.title()
    df[col] = df[col].replace(['Nan','None',''], np.nan)

# 5. Handle missing values with reason
for col in df.columns:
    missing = df[col].isnull().sum()
    if missing == 0:
        continue
    if df[col].dtype == 'object':
        mode_val = df[col].mode()[0]
        df[col] = df[col].fillna(mode_val)
        print(f"{col}: {missing} missing -> filled with MODE ({mode_val})")
    else:
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)
        print(f"{col}: {missing} missing -> filled with MEDIAN ({median_val})")

# 6. Outliers with IQR - cap, don't delete
for col in df.select_dtypes(include=np.number).columns:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5*IQR
    upper = Q3 + 1.5*IQR
    count = ((df[col] < lower) | (df[col] > upper)).sum()
    print(f"{col}: outliers = {count} -> capped to [{lower:.1f}, {upper:.1f}]")
    df[col] = df[col].clip(lower, upper)

print("\n=== AFTER ===")
print(f"Rows: {len(df)}")
print(f"Missing values: {df.isnull().sum().sum()}")
print(f"Duplicates: {df.duplicated().sum()}")

print("\n=== SUMMARY TABLE ===")
print(f"Rows {before_rows} -> {len(df)} | Missing {before_missing} -> {int(df.isnull().sum().sum())} | Duplicates {before_dup} -> 0")

# 7. Save
df.to_csv("clean_data.csv", index=False)
print("Saved clean_data.csv")