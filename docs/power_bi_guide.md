# Optional: recreate the dashboard in Power BI Desktop

The delivered dashboard is HTML, not a Power BI .pbix file. This guide lets you create a Power BI version yourself using the prepared table.

1. Open Power BI Desktop, select Get Data > Text/CSV and choose data/cleaned_sales.csv. Load the table. Rename it Sales in the model.
2. Check data types: order_date = Date; quantity = whole number; net_sales and profit = decimal number; order_id, category, region and month = text.
3. Create these measures using New measure:

```dax
Net Sales = SUM(Sales[net_sales])
Profit = SUM(Sales[profit])
Profit Margin = DIVIDE([Profit], [Net Sales])
Orders = DISTINCTCOUNT(Sales[order_id])
Units Sold = SUM(Sales[quantity])
Average Order Value = DIVIDE([Net Sales], [Orders])
```

Format profit margin as percentage and money measures as USD.

4. Add card visuals for all six measures.
5. Add a line chart: X-axis = month, Y-axis = Net Sales. Sort month ascending.
6. Add bar charts: category vs Net Sales, region vs Profit.
7. Add slicers for region, category and month.
8. With filters cleared compare the values against outputs/kpis.json. Save as Retail Sales.pbix if you create it.

Power BI report creation is optional and not completed in this package. Do not claim to have built a Power BI report until you have created and verified it.
