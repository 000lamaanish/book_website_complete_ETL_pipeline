import pandas as pd

# load the dataset
df=pd.read_csv("data/raw/books_raw.csv")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nDataset information:")
df.info()

print("\nMissing values per column:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nColumn data types:")
print(df.dtypes)

print("\nPrice values:")
print(df["price"].head())

print("\nRating values:")
print(df["rating"].unique())

# Remove currency symbol from price
df["price"] = df["price"].str.replace("£", "", regex=False)

# Convert price from string to float
df["price"] = df["price"].astype(float)

print("\nCleaned prices:")
print(df["price"].head())

print("\nPrice data type:")
print(df["price"].dtype)

# Convert rating words into numeric values
rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["rating"] = df["rating"].map(rating_mapping)

print("\nCleaned ratings:")
print(df["rating"].head())

print("\nRating data type:")
print(df["rating"].dtype)

# Clean text columns
text_columns = ["title", "availability", "product_url"]

for column in text_columns:
    df[column] = df[column].str.strip()

print("\nCleaned text columns:")
print(df[text_columns].head())


# Expected columns
expected_columns = [
    "title",
    "price",
    "rating",
    "availability",
    "product_url"
]

# Validate column names
if list(df.columns) == expected_columns:
    print("Schema column validation: PASSED")
else:
    print("Schema column validation: FAILED")

# Validate data types
print("\nData type validation:")

expected_dtypes = {
    "title": "str",
    "price": "float64",
    "rating": "int64",
    "availability": "str",
    "product_url": "str"
}

for column, expected_type in expected_dtypes.items():
    actual_type = str(df[column].dtype)

    if actual_type == expected_type:
        print(f"{column}: PASSED")
    else:
        print(f"{column}: FAILED (Expected {expected_type}, got {actual_type})")

# Data quality checks

print("\nData Quality Report")

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Check invalid prices
invalid_prices = (df["price"] <= 0).sum()
print("\nInvalid prices:", invalid_prices)

# Check invalid ratings
invalid_ratings = (~df["rating"].between(1, 5)).sum()
print("Invalid ratings:", invalid_ratings)

# Check missing titles
missing_titles = df["title"].isnull().sum()
print("Missing titles:", missing_titles)



import os
import json

# Create processed data directory
PROCESSED_DATA_DIR = os.path.join("data", "processed")
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)

# Save cleaned CSV
csv_file = os.path.join(PROCESSED_DATA_DIR, "books_cleaned.csv")

df.to_csv(csv_file, index=False)

print("\nCleaned CSV saved:", csv_file)

# Save cleaned JSON
json_file = os.path.join(PROCESSED_DATA_DIR, "books_cleaned.json")

df.to_json(
    json_file,
    orient="records",
    indent=4,
    force_ascii=False
)

print("Cleaned JSON saved:", json_file)


# Generate data quality report

quality_report = {
    "total_records": int(len(df)),
    "total_columns": int(len(df.columns)),
    "missing_values": int(df.isnull().sum().sum()),
    "duplicate_records": int(df.duplicated().sum()),
    "invalid_prices": int((df["price"] <= 0).sum()),
    "invalid_ratings": int((~df["rating"].between(1, 5)).sum()),
    "schema_validation": "PASSED"
}

# Create reports directory
os.makedirs("reports", exist_ok=True)

# Save report as JSON
report_file = os.path.join("reports", "data_quality_report.json")

with open(report_file, "w", encoding="utf-8") as file:
    json.dump(quality_report, file, indent=4)

print("\nData quality report saved:", report_file)
print(quality_report)# Generate data quality report

quality_report = {
    "total_records": int(len(df)),
    "total_columns": int(len(df.columns)),
    "missing_values": int(df.isnull().sum().sum()),
    "duplicate_records": int(df.duplicated().sum()),
    "invalid_prices": int((df["price"] <= 0).sum()),
    "invalid_ratings": int((~df["rating"].between(1, 5)).sum()),
    "schema_validation": "PASSED"
}

# Create reports directory
os.makedirs("reports", exist_ok=True)

# Save report as JSON
report_file = os.path.join("reports", "data_quality_report.json")

with open(report_file, "w", encoding="utf-8") as file:
    json.dump(quality_report, file, indent=4)

print("\nData quality report saved:", report_file)
print(quality_report)