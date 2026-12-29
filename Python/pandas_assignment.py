
import pandas as pd

# Load datasets
my_df = pd.read_csv("D:/MyProject/AI_Learning/Python/employees_messy.csv")
reference_df = pd.read_csv("D:/MyProject/AI_Learning/Python/employees_clean.csv")

print(my_df.head())
print(my_df.shape)
print(my_df.columns)

# Check missing values
print(my_df.isna().sum())
print("Total missing values:", my_df.isna().sum().sum())

# Check duplicates
print("Duplicate rows:", my_df.duplicated().sum())

duplicates = my_df[my_df.duplicated(keep=False)]
print(duplicates)

# Remove duplicate rows
cleaned_df = my_df.drop_duplicates().copy()

print("Original shape:", my_df.shape)
print("After removing duplicates:", cleaned_df.shape)

# Clean salary column
cleaned_df["salary_usd"] = (
    cleaned_df["salary_usd"]
    .astype("string")
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

cleaned_df["salary_usd"] = pd.to_numeric(
    cleaned_df["salary_usd"],
    errors="coerce"
)

# Clean reference salary
reference_df["salary_usd"] = (
    reference_df["salary_usd"]
    .astype("string")
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

reference_df["salary_usd"] = pd.to_numeric(
    reference_df["salary_usd"],
    errors="coerce"
)

reference_df = reference_df.drop_duplicates(
    subset=["employee_id"]
)

# Use employee_id to find missing salaries
salary_mapping = reference_df.set_index("employee_id")["salary_usd"]

cleaned_df["salary_usd"] = cleaned_df["salary_usd"].fillna(
    cleaned_df["employee_id"].map(salary_mapping)
)

print("Missing salaries:", cleaned_df["salary_usd"].isna().sum())

# Check missing age, city and rating
print(cleaned_df[cleaned_df["age"].isna()][["name", "age"]])
print(cleaned_df[cleaned_df["city"].isna()][["name", "city"]])
print(cleaned_df[cleaned_df["rating"].isna()][["name", "rating"]])

# Fill missing age
cleaned_df["age"] = cleaned_df["age"].fillna(30)

# Remove rows with missing name or department
cleaned_df = cleaned_df.dropna(
    subset=["name", "department"]
).copy()

# Remove unnecessary column
cleaned_df = cleaned_df.drop(
    columns=["join_date"],
    errors="ignore"
)

# Clean department names
cleaned_df["department"] = cleaned_df["department"].str.strip()
cleaned_df["department"] = cleaned_df["department"].str.title()

cleaned_df["department"] = cleaned_df["department"].replace({
    "Hr": "HR"
})

print("Departments:", cleaned_df["department"].unique())

# Sort by department and age
cleaned_df = cleaned_df.sort_values(
    by=["department", "age"],
    ascending=[True, False]
)

# Final checks
print("\nFinal dataset:")
print(cleaned_df.head(10))

print("\nFinal shape:", cleaned_df.shape)
print("\nMissing values:")
print(cleaned_df.isna().sum())

print("\nTotal missing values:", cleaned_df.isna().sum().sum())
print("Duplicate rows:", cleaned_df.duplicated().sum())

print("\nRating statistics:")
print(cleaned_df["rating"].describe())

print("\nAvailable cities:")
print(cleaned_df["city"].unique())

# Save cleaned dataset
cleaned_df.to_csv(
    "D:/MyProject/AI_Learning/Python/employees_cleaned_output.csv",
    index=False
)

print("\nFile saved successfully!")
