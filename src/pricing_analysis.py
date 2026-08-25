from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "products.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)


def expected_demand(row, price):
    demand = row["baseline_demand"] * (
        1 + row["price_elasticity"] * (price / row["current_price"] - 1)
    )
    return max(0.0, demand)


def optimize_row(row):
    # Practical guardrails: no extreme price movement and a minimum 5% cost buffer.
    low = max(row["current_price"] * 0.75, row["unit_cost"] * 1.05)
    high = row["current_price"] * 1.25
    prices = np.linspace(low, high, 101)

    demands = np.array([expected_demand(row, p) for p in prices])
    profits = (prices - row["unit_cost"]) * demands
    i = int(np.argmax(profits))

    current_demand = expected_demand(row, row["current_price"])
    current_profit = (row["current_price"] - row["unit_cost"]) * current_demand
    optimal_price = prices[i]
    optimized_demand = demands[i]
    optimized_profit = profits[i]

    return pd.Series({
        "optimal_price": round(optimal_price, 2),
        "expected_demand": round(optimized_demand, 2),
        "current_profit": round(current_profit, 2),
        "optimized_profit": round(optimized_profit, 2),
        "price_change_pct": round((optimal_price / row["current_price"] - 1) * 100, 2),
        "profit_uplift_pct": round((optimized_profit / current_profit - 1) * 100, 2),
    })


def main():
    df = pd.read_csv(DATA)
    results = df.join(df.apply(optimize_row, axis=1))

    category = (
        results.groupby("category", as_index=False)
        .agg(current_profit=("current_profit", "sum"), optimized_profit=("optimized_profit", "sum"))
    )
    category["profit_uplift_pct"] = (
        category["optimized_profit"] / category["current_profit"] - 1
    ) * 100

    results.to_csv(OUT / "optimized_prices.csv", index=False)
    category.to_csv(OUT / "category_summary.csv", index=False)

    plt.figure(figsize=(8, 5))
    x = np.arange(len(category))
    width = 0.36
    plt.bar(x - width / 2, category["current_profit"], width, label="Current")
    plt.bar(x + width / 2, category["optimized_profit"], width, label="Optimized")
    plt.xticks(x, category["category"])
    plt.ylabel("Contribution Profit")
    plt.title("Current vs Optimized Profit by Category")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "profit_uplift.png", dpi=160)
    plt.close()

    current = results["current_profit"].sum()
    optimized = results["optimized_profit"].sum()
    uplift = (optimized / current - 1) * 100

    print("Pricing & Profitability Optimization")
    print(f"Current portfolio contribution profit:  ${current:,.2f}")
    print(f"Optimized portfolio contribution profit: ${optimized:,.2f}")
    print(f"Expected profit uplift:                 {uplift:.2f}%")
    print("\nTop 10 products by expected profit uplift:")
    print(
        results[["product_id", "category", "current_price", "optimal_price", "profit_uplift_pct"]]
        .sort_values("profit_uplift_pct", ascending=False)
        .head(10)
        .to_string(index=False)
    )


if __name__ == "__main__":
    main()
