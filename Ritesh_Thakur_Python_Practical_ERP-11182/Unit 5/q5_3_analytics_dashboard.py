"""Unit 5 - Generate a four-chart sales analytics dashboard."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
OUTPUT = BASE / "dashboard.png"

def main():
    months = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun"])
    revenue = np.array([42000, 46000, 51000, 49000, 58000, 64000])
    expenses = np.array([26000, 28000, 31000, 30000, 34000, 37000])
    ad_spend = np.array([4000, 4500, 5200, 5000, 6200, 7000])
    profit = revenue - expenses
    categories = ["Electronics", "Stationery", "Accessories"]
    category_sales = [98000, 32000, 47000]
    order_values = np.array([450, 700, 900, 1200, 1500, 1800, 2200, 2600, 3100, 4200])

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Sales Analytics Dashboard — Ritesh Thakur (ERP-11182)", fontsize=14)

    axes[0, 0].plot(months, revenue, marker="o", label="Revenue")
    axes[0, 0].plot(months, expenses, marker="s", label="Expenses")
    axes[0, 0].set_title("Monthly Revenue vs Expenses")
    axes[0, 0].set_ylabel("Amount (₹)")
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    axes[0, 1].scatter(ad_spend, profit)
    axes[0, 1].set_title("Advertising Spend vs Profit")
    axes[0, 1].set_xlabel("Advertising spend (₹)")
    axes[0, 1].set_ylabel("Profit (₹)")
    axes[0, 1].grid(True, alpha=0.3)

    axes[1, 0].bar(categories, category_sales)
    axes[1, 0].set_title("Sales by Category")
    axes[1, 0].set_ylabel("Sales (₹)")

    axes[1, 1].hist(order_values, bins=5, edgecolor="black")
    axes[1, 1].set_title("Order Value Distribution")
    axes[1, 1].set_xlabel("Order value (₹)")
    axes[1, 1].set_ylabel("Number of orders")

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(OUTPUT, dpi=200, bbox_inches="tight")
    plt.show()
    print(f"Dashboard saved as: {OUTPUT}")

if __name__ == "__main__":
    main()
