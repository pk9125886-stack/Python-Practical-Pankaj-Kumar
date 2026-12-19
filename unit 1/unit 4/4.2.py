# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np


def main():
  np.random.seed(42)
  raw_1d = np.random.uniform(100, 1000, size=120)
  matrix_30x4 = raw_1d.reshape(30, 4)
  weekly_3x10x4 = matrix_30x4.reshape(3, 10, 4)

  # Introduce two invalid values and impute with column medians
  matrix_30x4[2, 1] = -10.0
  matrix_30x4[15, 3] = np.nan
  for col in range(4):
    valid_mask = (~np.isnan(matrix_30x4[:, col])) & (matrix_30x4[:, col] >= 0)
    median_val = np.median(matrix_30x4[valid_mask, col])
    matrix_30x4[~valid_mask, col] = median_val

  print("Store-wise Sum   :", np.round(matrix_30x4.sum(axis=0), 2))
  print("Store-wise Mean  :", np.round(matrix_30x4.mean(axis=0), 2))
  print("Store-wise Std   :", np.round(matrix_30x4.std(axis=0), 2))
  print("Best Day Index   :", matrix_30x4.argmax(axis=0))

  # Slice for Week 1 (first 10 days) of Store 0 & 1
  print("\nWeek 1, Store 0 & 1 (first 3 days):\n", np.round(weekly_3x10x4[0, :3, :2], 2))

  # Outliers above 90th percentile
  p90 = np.percentile(matrix_30x4, 90)
  outliers = matrix_30x4[matrix_30x4 > p90]
  print(f"\n90th Percentile Threshold: {p90:.2f}")
  print(f"Outlier Count: {len(outliers)} | Sample: {np.round(outliers[:5], 2)}")

  # Broadcasting: percentage share per day across stores
  daily_totals = matrix_30x4.sum(axis=1, keepdims=True)
  pct_share = (matrix_30x4 / daily_totals) * 100
  print("\nDay 1 Percentage Share per Store:", np.round(pct_share[0], 2))


if __name__ == "__main__":
  main()