let
    Source = Excel.CurrentWorkbook(){[Name="RawOrders"]}[Content],
    Typed = Table.TransformColumnTypes(Source, {
        {"OrderID", type text}, {"OrderDate", type date}, {"Region", type text},
        {"Category", type text}, {"Units", Int64.Type}, {"Price", Currency.Type},
        {"Cost", Currency.Type}, {"DiscountPct", Int64.Type}}, "en-IN"),
    Trimmed = Table.TransformColumns(Typed, {
        {"Region", each Text.Proper(Text.Trim(_)), type text},
        {"Category", each Text.Proper(Text.Trim(_)), type text},
        {"OrderID", each Text.Trim(_), type text}}),
    Unique = Table.Distinct(Trimmed),
    Checked = if Table.RowCount(Unique) <> Table.RowCount(Table.Distinct(Unique, {"OrderID"}))
        then error "An OrderID has conflicting values. Check RawOrders." else Unique,
    MonthKey = Table.AddColumn(Checked, "Period", each Date.Month([OrderDate]), Int64.Type),
    Sales = Table.AddColumn(MonthKey, "Revenue",
        each Number.Round([Units] * [Price] * (100 - [DiscountPct]) / 100, 2), Currency.Type),
    Margin = Table.AddColumn(Sales, "GrossProfit", each [Revenue] - [Units] * [Cost], Currency.Type)
in
    Margin
