import json, pandas as pd
d=json.load(open("docs/insights.json")); ins=d["insights"]; k=d["kpi"]
log=pd.read_csv("data/clean/cleaning_log.csv")
loglines="\n".join(f"| {r.Step} | {r.Result} |" for r in log.itertuples())
insl="\n".join(f"{i+1}. {t}" for i,t in enumerate(ins))

open("README.md","w",encoding="utf-8").write(f"""# Business Intelligence Dashboard — Tableau Public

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
- {int(k['orders']):,} orders · {int(k['customers'])} customers · 2024–2025 · 4 regions · 3 categories · 9 sub-categories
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
{insl}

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
""")

open(".gitignore","w").write("__pycache__/\n*.pyc\n.DS_Store\n~$*\n")

open("docs/Project_Report.md","w",encoding="utf-8").write(f"""# Project Report — Business Intelligence Dashboard using Tableau Public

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
- Retail orders, 2024–2025, {int(k['orders']):,} orders after cleaning, {int(k['customers'])} customers.
- Dimensions: Region, State, City, Segment, Category, Sub-Category, Customer, Order Date.
- Measures: Sales, Quantity, Discount, Profit.

## 5. Data cleaning
| Step | Result |
|---|---|
{loglines}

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
{insl}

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
""")

open("docs/Tableau_Build_Guide.md","w",encoding="utf-8").write("""# Tableau Public Build Guide (step by step)

## A. Connect data
1. Open Tableau Public → **Connect → Text file** → select `data/clean/retail_clean.csv`.
2. Data Source tab: confirm types — Order Date = Date, Sales/Profit/Discount = Number (decimal), Quantity = Number (whole), Region/State/City/Segment/Category/Sub-Category = String.
3. Right-click Region, State, City → **Geographic Role** → State/City (optional, for maps).

## B. Calculated fields (Analysis → Create Calculated Field)
- `Profit Ratio` = `SUM([Profit]) / SUM([Sales])`
- `Profit Flag` = `IF SUM([Profit]) < 0 THEN "Loss" ELSE "Profit" END`
- `Order Year` = `YEAR([Order Date])`
- `Repeat Customer` = `IF { FIXED [Customer ID] : COUNTD([Order ID]) } > 1 THEN "Repeat" ELSE "One-time" END`
- `Sales per Customer` = `SUM([Sales]) / COUNTD([Customer ID])`

## C. Worksheets
| # | Sheet name | Columns | Rows | Marks / format |
|---|---|---|---|---|
| 1 | KPI Sales | – | – | `SUM(Sales)` as Text; repeat for Profit, Profit Ratio, `COUNTD(Order ID)`, `COUNTD(Customer ID)` |
| 2 | Monthly Sales | MONTH(Order Date) (continuous) | SUM(Sales) | Line |
| 3 | Monthly Profit | MONTH(Order Date) | SUM(Profit) | Line |
| 4 | Sales by Category | SUM(Sales) | Category | Bar, sort descending |
| 5 | Profit by Sub-Category | SUM(Profit) | Sub-Category | Bar; Color = Profit Flag (Loss = orange) |
| 6 | Top 10 Customers | SUM(Sales) | Customer Name | Bar; Customer Name filter → Top 10 by Sales |
| 7 | Segment Analysis | Segment | SUM(Sales) | Bar; add Profit Ratio to Tooltip |
| 8 | Sales by Region | SUM(Sales) | Region | Bar |
| 9 | Region Map | – | – | Double-click State → Filled Map; Color = SUM(Sales) |
| 10 | Region x Category Heatmap | Category | Region | Mark type Square; Color = SUM(Sales); Label = SUM(Sales) |

## D. Dashboards
1. **New Dashboard** → Size: Automatic (or Fixed 1200 × 800).
2. Layout: top row = KPI sheets (horizontal container); middle = trend lines; bottom = bar charts / map / heatmap.
3. Create 3 dashboards: *Sales*, *Customer*, *Regional*, then one *Executive* dashboard combining the best views.
4. Add a **Text** object titled "Key Insights" and type the insights from `docs/insights.json`.

## E. Filters and interactivity
1. On any sheet: drag Region, Segment, Category, Year to **Filters** → right-click → **Show Filter**.
2. On the dashboard, filter dropdown → **Apply to Worksheets → Selected Worksheets** (select all) so one filter controls every chart.
3. Chart dropdown → **Use as Filter** (e.g., clicking a region bar filters all other charts).
4. Dashboard → **Actions → Add Action → Highlight** (Segment) and **Filter** (Region).
5. Edit **Tooltips** to show Sales, Profit, Profit Ratio.
6. Add a **Date range** filter on Order Date (Relative/Range of dates).

## F. Formatting tips
- One main colour (blue) for magnitude; orange only for loss/negative.
- Sort bars descending; add data labels to bars; remove gridlines you do not need.
- Give every sheet a clear title; hide field labels for rows/columns if redundant.

## G. Publish and store
1. **File → Save to Tableau Public As…** → name `BI_Dashboard` → sign in.
2. Browser opens with the public link — copy it into `README.md`.
3. **File → Save As** (twbx) is not available in Public for local files; instead use the **Download** option on the published viz page → *Tableau Workbook (.twbx)*, and save into `tableau_workbook/`.
4. Commit and push everything to GitHub (commands are in `README.md`).
""")

open("docs/Viva_QA.md","w",encoding="utf-8").write("""# Viva Preparation — Q&A

1. **What is Tableau Public?**
   - Free version of Tableau for building and publishing interactive visualizations; workbooks are saved publicly on Tableau's cloud.
2. **What is Business Intelligence?**
   - Process of turning raw business data into insights for decisions using dashboards and reports.
3. **Dimension vs Measure?**
   - Dimension: categorical/descriptive field (Region, Segment). Measure: numeric field aggregated (Sales, Profit).
4. **What is a dashboard?**
   - Collection of worksheets and objects on one canvas, usually interactive.
5. **Worksheet vs Dashboard vs Story?**
   - Worksheet: single view. Dashboard: multiple views together. Story: sequence of views with narrative.
6. **Which data cleaning steps were done?**
   - Removed duplicates, trimmed text, standardised case, unified date formats, dropped rows with missing Sales, added derived fields.
7. **Why CSV?**
   - Simple, lightweight, supported directly by Tableau Public.
8. **What filters did you use?**
   - Year, Region, Segment, Category, Order Date range; applied to all worksheets.
9. **Difference between filter and action filter?**
   - Quick filter: user selects from a list. Action filter: clicking a mark in one chart filters others.
10. **What is a calculated field?**
    - New field created using a formula, e.g., Profit Ratio = SUM(Profit)/SUM(Sales).
11. **What is a LOD expression?**
    - Level of Detail expression such as `{ FIXED [Customer ID] : COUNTD([Order ID]) }` computing at a chosen granularity.
12. **Which chart types and why?**
    - Line for trend, bar for comparison, heatmap for two-dimension intensity, histogram for distribution.
13. **Main insights?**
    - See `docs/insights.json` / report section 8 (West leads; Tables & Bookcases lose money; high discounts hurt margin; Q4 peak).
14. **Why is Profit negative for some products?**
    - High discounts and low base margin on Tables and Bookcases.
15. **Limitations of Tableau Public?**
    - Data is public; no private saving; row limit (15 million); limited data connectors.
16. **Why GitHub?**
    - Version control, backup, sharing; stores data, scripts, workbook and docs.
17. **Is the data real?**
    - No, it is synthetic data generated for practice.
18. **Future scope?**
    - Forecasting, RFM customer segmentation, live connections, mobile layouts.
""")
