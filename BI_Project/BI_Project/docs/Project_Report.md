# Project Report — Business Intelligence Dashboard using Tableau Public

## 1. Aim
- Build an interactive BI dashboard from a business dataset using Tableau Public.

## 2. Objectives
- Connect and clean business data (CSV).
- Create sales, customer and regional visualizations.
- Add filters and interactivity.
- Highlight key business insights for decision-making.
- Store workbook, datasets and documentation on GitHub.

## 3. Tools
- Tableau Public (visualization), CSV/Excel (data), Python (data generation, cleaning, previews), GitHub (version control).

## 4. Dataset
- Retail orders, 2024–2025, 1,191 orders after cleaning, 179 customers.
- Dimensions: Region, State, City, Segment, Category, Sub-Category, Customer, Order Date.
- Measures: Sales, Quantity, Discount, Profit.

## 5. Data cleaning
| Step | Result |
|---|---|
| Raw rows | 1215 |
| Duplicate rows removed | 12 |
| Text columns trimmed + standardised case | done |
| Unparseable dates | 0 |
| Rows dropped (missing Sales) | 10 |
| Final clean rows | 1193 |

- Duplicates removed, text trimmed and standardised (title case), mixed date formats unified to YYYY-MM-DD.
- Rows with missing Sales dropped (cannot be imputed reliably).
- Derived fields added: Year, Month, Quarter, Profit Margin %, Ship Days.

## 6. Methodology
1. Raw CSV inspected for quality issues.
2. Cleaned with pandas (`scripts/02_clean_data.py`).
3. Cleaned CSV connected to Tableau Public.
4. Worksheets built for sales, customer, region.
5. Worksheets combined into dashboards with filters/actions.
6. Published to Tableau Public; files stored on GitHub.

## 7. Visualizations
- **Sales:** KPI cards, monthly sales line, monthly profit line, sales by category, profit by sub-category.
- **Customer:** top 10 customers, segment sales, segment margin, customers by segment, orders-per-customer histogram.
- **Regional:** sales by region, margin by region, top states, Region × Category heatmap.
- **Interactivity:** quick filters (Year, Region, Segment, Category, Date), Use-as-Filter actions, tooltips.

## 8. Key findings
1. Total sales ₹6.10 Cr with profit ₹38.8 L (margin 6.4%).
2. West region leads sales (₹221 L); East has the lowest margin (5.4%).
3. Technology is the top category (₹403 L sales); best profit sub-category: Laptops.
4. Loss-making sub-category: Tables, Bookcases.
5. Margin falls from 10.8% (no discount) to -9.0% at 30-40% discount.
6. Oct–Dec drives 36% of sales (seasonal peak).
7. Top 10 customers give 27% of sales; 92% of customers ordered more than once.

## 9. Recommendations
- Review pricing/discount policy: deep discounts (30–40%) turn orders loss-making.
- Re-price or reduce discounts on Tables and Bookcases (loss-making).
- Increase stock and marketing ahead of Oct–Dec peak.
- Grow the East region (smallest sales, lowest margin); protect West and North.
- Run loyalty programmes for top customers and high-margin Corporate segment.

## 10. Conclusion
- Tableau Public converts raw transactions into an interactive dashboard that makes trends, loss areas and top customers visible at a glance and supports data-driven decisions.

## 11. Limitations / future scope
- Synthetic data; no forecasting; Tableau Public data is publicly visible.
- Future: forecasting, cohort/RFM analysis, live data sources.
