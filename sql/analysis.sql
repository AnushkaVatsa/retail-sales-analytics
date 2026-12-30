-- SQLite queries: sales table contains completed, cleaned line items only.
-- Run with sqlite3 outputs/retail.db < sql/analysis.sql or a SQLite GUI.
-- 1. Executive KPIs (order count is DISTINCT, not row count)
SELECT ROUND(SUM(net_sales),2) AS revenue, ROUND(SUM(profit),2) AS profit,
       COUNT(DISTINCT order_id) AS orders, SUM(quantity) AS units,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(net_sales),0),2) AS margin_pct
FROM sales;
-- 2. Monthly trend
SELECT month, ROUND(SUM(net_sales),2) AS revenue, ROUND(SUM(profit),2) AS profit
FROM sales GROUP BY month ORDER BY month;
-- 3. Category performance
SELECT category, ROUND(SUM(net_sales),2) AS revenue, ROUND(SUM(profit),2) AS profit,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(net_sales),0),2) AS margin_pct
FROM sales GROUP BY category ORDER BY profit DESC;
-- 4. Region profitability
SELECT region, ROUND(SUM(profit),2) AS profit FROM sales GROUP BY region ORDER BY profit DESC;
-- 5. Discount and profitability
SELECT discount_band, COUNT(*) AS lines, ROUND(SUM(net_sales),2) AS revenue,
       ROUND(SUM(profit),2) AS profit, ROUND(100.0*SUM(profit)/NULLIF(SUM(net_sales),0),2) AS margin_pct
FROM sales GROUP BY discount_band ORDER BY MIN(discount);
-- 6. Loss-making products / line items
SELECT product, COUNT(*) AS loss_lines, ROUND(SUM(profit),2) AS loss
FROM sales WHERE profit < 0 GROUP BY product ORDER BY loss;
