# Tableau Public Build Guide (step by step)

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
