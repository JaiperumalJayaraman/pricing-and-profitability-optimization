# Pricing & Profitability Optimization

## Problem Statement
A consumer business wants to improve profitability without relying on blanket price increases. Management needs a simple, explainable framework to identify products that are underpriced, estimate the demand impact of price changes, and recommend prices that maximize contribution profit.

This project presents a consulting-style pricing diagnostic using product-level demand, cost, competitive-price, and price-elasticity assumptions.

## Approach

1. **Build the commercial baseline**
   - Measure current price, unit cost, demand, and contribution profit.
   - Calculate current product and category economics.

2. **Estimate price response**
   - Use a simple price-elasticity relationship to estimate demand after a price change.
   - Keep the model transparent so business users can understand the trade-off between price and volume.

3. **Optimize price**
   - Test a practical range of prices around the current price.
   - Select the price that maximizes expected contribution profit while respecting a minimum margin and a controlled price-change range.

4. **Translate analysis into actions**
   - Prioritize products with meaningful profit upside.
   - Compare current versus recommended price, demand, and profit.
   - Aggregate results by category for management-level decisions.

## Key Insights

Using the included deterministic sample data, the model identifies a portfolio-level **5.8% expected contribution-profit uplift** versus current pricing. The recommended prices increase portfolio revenue/profit economics while allowing demand to respond to price sensitivity rather than assuming volume stays constant.

Category-level profit uplift in the sample is approximately:

| Category | Expected Profit Uplift |
|---|---:|
| Grocery | 7.3% |
| Beauty | 7.1% |
| Electronics | 6.9% |
| Sports | 4.7% |
| Home | 3.6% |

The main consulting takeaway is that **pricing should be differentiated by product economics and elasticity**, rather than applying one percentage increase across the portfolio.

## Deliverables

- `data/products.csv` — deterministic sample commercial dataset.
- `src/pricing_analysis.py` — end-to-end pricing diagnostic and optimization.
- `outputs/optimized_prices.csv` — generated product-level recommendations after running the analysis.
- `outputs/category_summary.csv` — generated management summary by category.
- `outputs/profit_uplift.png` — generated visualization of current versus optimized profit.
- `requirements.txt` — Python dependencies.

## Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib

## How to Run

```bash
git clone https://github.com/JaiperumalJayaraman/pricing-and-profitability-optimization.git
cd pricing-and-profitability-optimization

pip install -r requirements.txt
python src/pricing_analysis.py
```

The script reads `data/products.csv`, evaluates candidate prices, prints the executive summary, and writes the recommendation files and chart into `outputs/`.

## Model Notes

The demand model is intentionally simple and interpretable:

`Expected Demand = Baseline Demand × [1 + Elasticity × (New Price / Current Price - 1)]`

`Expected Profit = (New Price - Unit Cost) × Expected Demand`

This is a **decision-support prototype**, not a production revenue-management system. In a real consulting engagement, the next step would be to replace assumed elasticity with transaction-level estimation, add customer segments and promotions, test recommendations experimentally, and introduce inventory/capacity constraints.
