# Sales performance dashboard

Which categories generate sales, and which keep the most gross profit per rupee? This Excel dashboard follows **1,537 synthetic retail orders** across four regions during 2025.

[Download the Excel workbook](Sales.xlsx) · [Read the Power Query steps](SalesClean.pq) · [Inspect the source data](sales.csv)

![Excel dashboard with monthly trends, region and category results](preview.png)

## Findings

| Measure | 2025 result |
| --- | ---: |
| Revenue after discounts | ₹9,033,057.50 |
| Gross profit | ₹2,525,517.50 |
| Gross margin | 27.96% |
| Units sold | 3,717 |

**Furniture generates 57.3% of sales and earns a 20.16% margin.** Textiles earns 42.69% on a smaller sales base. Compare product mix and discounts before allocating more promotion space to furniture.

**West trails the overall margin by about 6.5 percentage points.** The sample intentionally gives West deeper discounts. A useful follow-up is to compare margins within the same category at similar discount levels.

November narrowly leads October by ₹75 in revenue. Treat those months as a shared peak when planning stock.

## How to explore it

1. Open [Sales.xlsx](Sales.xlsx) in desktop Excel with Power Query support. The saved results are visible immediately.
2. Use **Dashboard** for monthly results and charts. Peach shading marks margins below the full-year margin.
3. Open **Breakdown** to filter either native PivotTable by region or category. Each filter affects its own table. The dashboard keeps the full-year comparison visible.
4. Compare **Orders** with **Clean** to see the transformations and computed columns.

## Refresh and reproduce

The workbook reads its embedded `RawOrders` table. No external path, account or macro is needed. To test a change, edit Units in a unique row of **Orders**, then refresh the **SalesClean** query under Data → Queries & Connections. Once it finishes, refresh the PivotTables on **Breakdown**. Check that both unfiltered totals match Dashboard. Use a copy to preserve the original sample.

[generate.py](generate.py) rebuilds the CSV and prints independent control totals with Python 3.10+.

```sh
python generate.py
```

The input contains 1,549 rows, including 12 repeated orders. Each order represents one product category. Power Query assigns types, trims region names, normalizes case and removes duplicate rows. Conflicting records with the same order ID raise an error. The standalone M file mirrors the embedded query.

Revenue equals units × unit price × (1 − discount percentage / 100). Gross profit subtracts units × unit cost. Margin divides aggregate gross profit by revenue. Excel displays rounded rupees and calculates with the underlying amounts.

This template is scoped to the four listed regions and categories, calendar 2025 and up to 10,000 clean rows. Extend the dashboard formulas and labels before changing that scope.
