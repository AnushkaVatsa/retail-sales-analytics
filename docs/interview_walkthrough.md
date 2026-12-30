# Understand your project before an interview

## The story in 60 seconds

This AI-assisted portfolio project models a fictional retail business. I reviewed the analytics workflow from raw sales transactions to a cleaned order-line dataset, SQL aggregations and an interactive dashboard. The simulated input had duplicate lines, missing geography and cancelled transactions. I studied how the pipeline removes duplicate line IDs, retains unknown regions and filters cancelled orders. The report measures net sales, gross product profit, margin and distinct orders. One interesting result is that Furniture has the largest revenue but Technology has the largest profit. I would investigate high-discount products and test any recommendations with real data.

Only say you personally implemented or validated something if you actually did. Be transparent that AI helped build the starter project.

## How each file works

- src/generate_data.py: creates random-but-repeatable practice records. A seed means the same data is produced each time.
- src/analyze.py: pandas reads the CSV into a DataFrame (a table), cleans it, calculates new columns, groups rows and exports a SQLite database and dashboard.
- sql/analysis.sql: SELECT chooses columns; SUM adds numeric values; GROUP BY aggregates data by a category; COUNT(DISTINCT order_id) counts unique purchases; WHERE filters lines.
- outputs/dashboard.html: an offline interactive dashboard. JavaScript filters raw completed line data and recalculates metrics for the selected region, month and category.
- outputs/*.csv: precomputed summaries that can be opened in Excel.

## Essential concepts with simple examples

**Granularity:** one receipt with a chair and a desk is two order lines, but only one order.

**Data cleaning:** duplicated copies inflate sales. Remove duplicates by line ID, not order ID, so different products in one order survive.

**Missing data:** a missing region does not mean the sale never happened. Keep the sale and label its region Unknown.

**Cancelled orders:** exclude them because the project defines revenue as completed transactions.

**Revenue and profit:** two chairs priced at $100 each, with a 10% discount, produce $180 net revenue. If unit cost is $60, product cost is $120 and profit is $60.

**Margin:** $60 / $180 × 100 = 33.33%. Use total profit / total revenue for company margin.

**Distinct count:** counting rows gives line items, not unique purchases.

**SQL:** GROUP BY category is like sorting receipts into buckets and adding the values in each bucket.

## Interview questions

1. Why did you not use order_id to remove duplicates? Multiple items can belong to one order.
2. Why keep negative profit? It can reflect a valid loss-making sale and is useful for investigation.
3. Why can a category have high sales but low margin? High product costs or discounts can reduce profit.
4. Did discounts cause the lower margin? Not established. The result is descriptive and is affected by product mix and simulation assumptions.
5. Why use Python and SQL together? Python automates data preparation and reusable outputs; SQL is useful for querying structured data.
6. What would you improve with real data? Add returns, shipping and operating costs; verify source quality, add customer cohorts, and evaluate discount decisions with appropriate evidence.
7. What does the dashboard filter? Region, category and month. It recomputes KPIs from matching line records.
8. Is the data real? No, it is synthetic, deliberately generated to demonstrate the workflow.

## 15-minute practice

1. Open the offline dashboard. Write down the unfiltered revenue and margin.
2. Select Furniture, then compare its margin to Technology.
3. Open outputs/by_discount_band.csv in Excel. Explain the three margins.
4. Open src/analyze.py and identify where duplicate records, cancelled lines and net sales are handled.
5. Run the project locally if possible. Change the filter selections and verify that reset restores totals.
6. Add one independent finding to your own README and explain why it matters. This makes the exercise genuinely yours.
