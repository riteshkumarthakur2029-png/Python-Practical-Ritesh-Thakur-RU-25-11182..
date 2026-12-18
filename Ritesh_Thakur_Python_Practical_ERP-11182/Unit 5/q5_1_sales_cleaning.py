"""Unit 5 - Clean sales data with NumPy and Pandas."""
from pathlib import Path
import numpy as np
import pandas as pd

BASE = Path(__file__).parent
INPUT_FILE = BASE / "sales_data.csv"
OUTPUT_FILE = BASE / "cleaned_sales_data.csv"

def main():
    sample = pd.DataFrame({
        "Order_ID": [1001, 1002, 1003, 1003, 1005, 1006, 1007],
        "Region": ["North", "South", None, None, "West", "East", "North"],
        "Product": ["Laptop", "Mouse", "Keyboard", "Keyboard", "Monitor", "Mouse", "Laptop"],
        "Units_Sold": [2, 5, 3, 3, np.nan, 4, 1],
        "Unit_Price": [50000, 600, 1200, 1200, 9000, 600, 50000],
    })
    sample.to_csv(INPUT_FILE, index=False)
    df = pd.read_csv(INPUT_FILE)

    print("--- ORIGINAL DATA ---")
    print(df.to_string(index=False))
    print("\nMissing values before cleaning:\n", df.isnull().sum())

    df = df.drop_duplicates().copy()
    if df["Region"].isnull().any():
        df["Region"] = df["Region"].fillna(df["Region"].mode().iloc[0])
    if df["Units_Sold"].isnull().any():
        df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())

    df["Units_Sold"] = df["Units_Sold"].astype(int)
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    df.to_csv(OUTPUT_FILE, index=False)

    print("\n--- CLEANED DATA ---")
    print(df.to_string(index=False))
    print("\nSales by region:\n", df.groupby("Region")["Total_Sales"].sum())
    print("\nDescriptive statistics:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())
    print(f"\nSaved cleaned data to: {OUTPUT_FILE.name}")

if __name__ == "__main__":
    main()
