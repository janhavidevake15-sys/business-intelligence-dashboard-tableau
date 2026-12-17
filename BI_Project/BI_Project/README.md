# Business Intelligence Dashboard — Tableau Public

Interactive BI dashboard project: connect & clean retail data, build sales / customer / regional views in Tableau Public, add filters and highlight business insights.

## Repository structure
```
BI_Project/
├── data/raw/retail_raw.csv          # raw data with deliberate quality issues
├── data/clean/retail_clean.csv      # cleaned dataset -> connect this in Tableau
├── data/clean/cleaning_log.csv      # what the cleaning step changed
├── scripts/                         # Python: generate, clean, render previews, write docs
├── dashboards/                      # dashboard preview images (PNG)
├── tableau_workbook/                # save your .twbx exported from Tableau Public here
└── docs/                            # report, Tableau build guide, viva Q&A, insights
```

## Dataset (retail_clean.csv)
- 1,191 orders · 179 customers · 2024–2025 · 4 regions · 3 categories · 9 sub-categories
- Key fields: Order Date, Region, State, City, Segment, Category, Sub-Category, Sales, Quantity, Discount, Profit
- Synthetic data generated for learning — not real company data.

## Dashboard previews
| File | Content |
|---|---|
| `dashboards/1_sales_dashboard.png` | KPIs, monthly sales/profit trend, category sales, sub-category profit |
| `dashboards/2_customer_dashboard.png` | Top customers, segment sales/margin, order distribution |
| `dashboards/3_regional_dashboard.png` | Region/state sales, margin, Region × Category heatmap |
| `dashboards/4_executive_dashboard.png` | Combined view with filter panel and key insights |

> Note: the PNGs are **Tableau-style previews rendered with Python (matplotlib)**. The real interactive workbook must be built in Tableau Public using `docs/Tableau_Build_Guide.md`, then saved to `tableau_workbook/` and published.

## How to run the scripts
```
pip install pandas matplotlib
python scripts/01_generate_data.py
python scripts/02_clean_data.py
python scripts/03_make_dashboards.py
```

## Key insights
1. Total sales ₹6.10 Cr with profit ₹38.8 L (margin 6.4%).
2. West region leads sales (₹221 L); East has the lowest margin (5.4%).
3. Technology is the top category (₹403 L sales); best profit sub-category: Laptops.
4. Loss-making sub-category: Tables, Bookcases.
5. Margin falls from 10.8% (no discount) to -9.0% at 30-40% discount.
6. Oct–Dec drives 36% of sales (seasonal peak).
7. Top 10 customers give 27% of sales; 92% of customers ordered more than once.

## Push to GitHub
```
git init
git add .
git commit -m "BI dashboard project: data, scripts, dashboards, docs"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```
Add your Tableau Public link here: `https://public.tableau.com/app/profile/<you>/viz/<workbook>`
