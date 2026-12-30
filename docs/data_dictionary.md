# Data dictionary and methodology

The raw dataset has synthetic order-line records for a fictional retailer, generated deterministically using Python seed 42. All monetary values are USD.

| Field | Meaning |
|---|---|
| line_id | Identifier for a single item line; expected unique |
| order_id | Identifier for the whole purchase; can repeat across lines |
| order_date | Calendar date in 2025 |
| region | North, South, East, West; missing values retained as Unknown |
| segment | Synthetic buyer type |
| category, product | Product classification and name |
| quantity | Units on this line |
| unit_price | Pre-discount retail price per unit |
| unit_cost | Product cost per unit |
| discount | Fraction between 0 and 1; 0.20 means 20% |
| status | Completed or Cancelled |
| month | YYYY-MM, derived from order_date |
| gross_sales | quantity × unit_price |
| net_sales | gross_sales × (1 − discount) |
| cost | quantity × unit_cost |
| profit | net_sales − cost |
| discount_band | 0–10%, 15–25% or 30%+; only the generator's discrete values occur |

## Cleaning audit

Raw rows 3,696 → remove 18 duplicate line IDs → 3,678 unique lines → exclude 158 cancelled lines → 3,520 completed lines. Preserve missing region as Unknown rather than guessing or deleting those transactions (12 unique lines before filtering). When a duplicate has a known region, keep the known record. Other fields agree in the generated duplicates.

Order counts use distinct order IDs. Profit margin is total profit / total net sales, not the average of row-level profit margins. Amounts are rounded at the line level to cents. Negative profit is valid; do not remove it as an error.

## Scope

This is a data analytics simulation, not analysis of a real company. Generated region distributions and product pricing were chosen for practice. No customer identities are included. No causal claim can be made about discount differences.
