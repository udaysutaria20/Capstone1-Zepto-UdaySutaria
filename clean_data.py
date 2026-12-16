
import pandas as pd

df = pd.read_csv("data/raw_daily_sales.csv")


# Print row count and distinct SKU count
def show_counts(label, data):
    print(
        label,
        "| Rows:", len(data),
        "| Distinct SKUs:", data["sku_id"].nunique()
    )


# Rule 1: Remove exact duplicate rows
show_counts("Rule 1 - Before", df)

rows_before = len(df)
df = df.drop_duplicates()
duplicates_removed = rows_before - len(df)

show_counts("Rule 1 - After", df)
print("Exact duplicate rows removed:", duplicates_removed)


# Rule 2: Normalize SKU IDs
show_counts("Rule 2 - Before", df)

df["sku_id"] = df["sku_id"].str.strip().str.upper()

show_counts("Rule 2 - After", df)


# Rule 3: Convert selling price into INR numbers
show_counts("Rule 3 - Before", df)

df["price_inr"] = (
    df["selling_price"]
    .astype(str)
    .str.replace(r"\D", "", regex=True)
)

df["price_inr"] = pd.to_numeric(
    df["price_inr"], errors="coerce"
)

show_counts("Rule 3 - After", df)


# Rule 4: Blank units_sold values above 1000
show_counts("Rule 4 - Before", df)

invalid_count = (pd.to_numeric(
    df["units_sold"], errors="coerce"
) > 1000).sum()

df["units_sold"] = pd.to_numeric(
    df["units_sold"], errors="coerce"
)

df.loc[df["units_sold"] > 1000, "units_sold"] = pd.NA

show_counts("Rule 4 - After", df)
print("Invalid units blanked:", invalid_count)


# Rule 5: Keep other missing units_sold values blank
show_counts("Rule 5 - Before", df)

blank_before = df["units_sold"].isna().sum()

# Do not fill missing values with zero.
blank_after = df["units_sold"].isna().sum()

show_counts("Rule 5 - After", df)
print("Existing blank values preserved:", blank_after)


# Select required columns
df = df[
    ["sale_date", "sku_id", "units_sold", "price_inr"]
]

# Save cleaned data
df.to_csv("data/clean_daily_sales.csv", index=False)

print("\nCleaning completed.")
print("Final shape:", df.shape)
print("Final distinct SKUs:", df["sku_id"].nunique())
print("Final blank units_sold:", df["units_sold"].isna().sum())
