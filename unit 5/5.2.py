# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 5
# Question: 5.3 - Executive Business Analytics Dashboard

import matplotlib.pyplot as plt
import numpy as np


def main():
  months = [
      "Jan", "Feb", "Mar", "Apr", "May", "Jun",
      "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
  ]
  revenue = np.array([45, 48, 52, 50, 58, 63, 61, 67, 72, 75, 80, 88])
  expenses = np.array([32, 34, 35, 36, 38, 40, 41, 43, 45, 47, 50, 52])
  profit = revenue - expenses
  ad_spend = np.array([4, 5, 5.5, 5, 6.2, 7, 6.8, 7.5, 8.2, 8.5, 9, 10])

  categories = ["Electronics", "Apparel", "Home", "Books", "Sports"]
  cat_sales = [320, 210, 180, 95, 140]
  np.random.seed(0)
  order_values = np.random.normal(loc=1500, scale=400, size=200)

  fig, axes = plt.subplots(2, 2, figsize=(12, 8))
  fig.suptitle("Executive Business Analytics Dashboard (2026)", fontsize=15, fontweight="bold")

  # 1. Line Plot
  axes[0, 0].plot(months, revenue, marker="o", label="Revenue ($k)")
  axes[0, 0].plot(months, expenses, marker="s", label="Expenses ($k)")
  axes[0, 0].set_title("Monthly Revenue vs. Expenses")
  axes[0, 0].legend()
  axes[0, 0].grid(True, linestyle="--", alpha=0.5)

  # 2. Scatter Plot
  axes[0, 1].scatter(ad_spend, profit, color="teal", s=60, edgecolors="black")
  axes[0, 1].set_title("Ad Spend vs. Profit")
  axes[0, 1].set_xlabel("Ad Spend ($k)")
  axes[0, 1].set_ylabel("Profit ($k)")
  axes[0, 1].grid(True, linestyle="--", alpha=0.5)

  # 3. Bar Chart
  axes[1, 0].bar(categories, cat_sales, color=["#2b5c8f", "#4c8cb5", "#72b0c9", "#9ccbd9", "#c2e0e8"])
  axes[1, 0].set_title("Category-wise Sales ($k)")
  axes[1, 0].set_ylabel("Sales ($k)")
  axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

  # 4. Histogram
  axes[1, 1].hist(order_values, bins=18, color="#3b7a57", edgecolor="white", alpha=0.85)
  axes[1, 1].set_title("Order-Value Distribution")
  axes[1, 1].set_xlabel("Order Value (Rs.)")
  axes[1, 1].set_ylabel("Frequency")
  axes[1, 1].grid(axis="y", linestyle="--", alpha=0.5)

  plt.tight_layout(rect=[0, 0.03, 1, 0.95])
  plt.savefig("dashboard.png", dpi=150)
  print("Saved dashboard.png successfully.")


if __name__ == "__main__":
  main()