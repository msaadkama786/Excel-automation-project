
import pandas as pd
import os

# 1. Read Excel file
input_file = "input/employee_data.xlsx"

df = pd.read_excel(input_file)

print("Original Data:")
print(df)

# 2. Clean column names
df.columns = df.columns.str.strip().str.lower()

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Remove completely empty rows
df = df.dropna(how="all")

# 5. Clean text columns
text_columns = df.select_dtypes(
    include="object"
).columns

for col in text_columns:
    df[col] = df[col].str.strip().str.title()

# 6. Handle missing values
df["salary"] = df["salary"].fillna(
    df["salary"].median()
)

df["department"] = df["department"].fillna(
    "Unknown"
)

# 7. Convert salary to numeric
df["salary"] = pd.to_numeric(
    df["salary"], errors="coerce"
)

# 8. Sort by salary
df = df.sort_values(
    by="salary", ascending=False
)

# 9. Create output folder
os.makedirs("output", exist_ok=True)

# 10. Export cleaned Excel
df.to_excel(
    "output/cleaned_employee_data.xlsx",
    index=False
)

print("Data cleaning completed!")
print(df)
