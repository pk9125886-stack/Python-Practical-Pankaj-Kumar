# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd


def main():
  data = {
      "Order_ID": [
          101, 102, 103, 104, 105, 106, 107, 108,
          109, 110, 111, 112, 113, 114, 115, 101, 105
      ],
      "Date": pd.date_range("2026-01-01", periods=15).tolist()
      + [pd.Timestamp("2026-01-01"), pd.Timestamp("2026-01-05")],
      "Region": [
          "North", "South", "East", "West", "North", "South", "East", "West",
          "North", np.nan, "East", "West", "North", "South", "East", "North", "North"
      ],
      "Category": [
          "Tech", "Office", "Tech", "Furniture", "Tech", "Office", "Furniture",
          "Tech", "Office", "Tech", "Furniture", "Office", "Tech", "Furniture",
          "Office", "Tech", "Tech"
      ],
      "Product": [f"Item_{i}" for i in range(1, 16)] + ["Item_1", "Item_5"],
      "Units_Sold": [
          5, 3, np.nan, 2, 7, 4, 1, 6, 8, 3, np.nan, 5, 4, 2, 6, 5, 7
      ],
      "Unit_Price": [
          500, 120, 800, 1500, 450, 100, 1200, 600, 150, 750, 1100, 200, 550, 1300, 180, 500, 450
      ],
  }

  df = pd.DataFrame(data)
  print(f"Initial Shape: {df.shape}")

  # Clean duplicates and missing values
  df = df.drop_duplicates().copy()
  df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
  df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

  # Compute Total_Sales
  df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

  print(f"Cleaned Shape: {df.shape}")
  print("\nTop 3 rows via iloc:\n", df.iloc[:3])
  print("\nFiltered (Total_Sales > 3000) via loc:\n", df.loc[df["Total_Sales"] > 3000, ["Order_ID", "Region", "Total_Sales"]])

  summary = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
  print("\nGrouped Summary:\n", summary)
  print("\nStatistical Description:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())


if __name__ == "__main__":
  main()