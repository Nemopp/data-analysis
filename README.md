# E-commerce Revenue and Profitability Investigation

This project uses Faker and NumPy to create synthetic e-commerce order data, then explores revenue, profit, discounts, returns, products, customers, and monthly performance.

> **Important:** The dataset is synthetic. It contains no real customer or company data. Results below describe this generated sample only; they do not establish real-world behavior or causation.

## Questions, charts, and answers

### 1. How does average profit change as the discount increases?

![Average profit by discount level](assets/average-profit-by-discount.png)

**Answer:** In the 100,000-row sample, average profit declines at each higher discount level. It is ₹230.78 at 0% discount and −₹18.91 at 40%. This is a pattern built into the synthetic data, not evidence that real discounts cause lower profit.

### 2. How do monthly revenue and profit vary over time?

![Monthly revenue and profit](assets/monthly-revenue-profit.png)

**Answer:** Both measures fluctuate from month to month across the generated 2023–2025 dates. The generator does not model a real seasonal or growth pattern, so these movements are illustrative only.

### 3. Do return rates rise as discounts increase?

![Return rate by discount level](assets/return-rate-by-discount.png)

**Answer:** Return rates range from 7.75% to 8.47% across discount levels, with no clear increase as discounts rise. Returns are generated independently of discount level, so this is expected by design.

### 4. Which products have the highest total profit in this sample?

![Top 10 products by total profit](assets/top-products-by-profit.png)

**Answer:** The chart ranks the ten products with the highest total generated profit. The top three are Eos Towel 0278 (₹44,463.56), Expedita Blender 0475 (₹44,307.45), and Ratione Sofa 0412 (₹44,256.49). Product demand and rankings are synthetic.

### 5. How often do generated customers place orders?

![Order frequency across synthetic customers](assets/customer-order-frequency.png)

**Answer:** The 100,000 rows represent 12,494 generated customers. The median is 8 orders per customer, and 99.73% of customers have more than one order. This repeat-purchase pattern is produced by the generator’s customer-pool design.

## Reproducibility

The charts are generated from 100,000 synthetic rows with seed 42. Install the packages listed in `requirements.txt`, then run `python generate_assets.py` from the project folder. The script writes all five PNG charts to `assets/` and does not need the large CSV.

The separate `fake_data_generator.py` script creates a CSV with 1,000,000 rows by default. The generated CSV is intentionally not committed because it is over 300 MB. Set the `ROW_COUNT` environment variable before running either script to change its row count.

## Tools and methods

Python, pandas, NumPy, Faker, Matplotlib, Seaborn, SciPy, and Plotly. The project explores data distributions, discount and profitability summaries, product and customer aggregations, return rates, monthly trends, and statistical tests.

## Limitations

- Faker supplies plausible-looking values; the generator defines the relationships and distributions.
- These charts are descriptive summaries of synthetic data, not business recommendations.
- The statistical tests in `statistical_eda.py` operate on generated observations. Statistical significance would not prove causality or real-world significance.
- Other exploratory scripts remain in progress and may expect local files or derived columns. The README charts are generated independently by `generate_assets.py`.
