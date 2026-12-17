"""Build the reproducible 2025 sales extract and independent control totals."""
import csv
from collections import Counter
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent


def generate():
    rng = Random(41)
    items = {"Lighting": (1600, 920), "Textiles": (950, 490),
             "Furniture": (6200, 4480), "Storage": (2100, 1170)}
    rows = []
    sales, profit = Counter(), Counter()
    for month in range(1, 13):
        for region, base in zip(["East", "North", "South", "West"], [24, 31, 35, 28]):
            count = base + rng.randrange(-5, 6) + (15 if month in (10, 11) else 0)
            for _ in range(count):
                category = rng.choice(list(items))
                price, cost = items[category]
                units = rng.randint(1, 4)
                discount = rng.choice([0, 5, 10, 15] if region != "West" else [10, 15, 20, 25])
                name = region if rng.random() > .12 else " " + region.lower()
                rows.append([f"S{len(rows)+1:05}", f"2025-{month:02}-{rng.randint(1,28):02}",
                             name, category, units, price, cost, discount])
                net = units * price * (100-discount) / 100
                for key in (region, category, month, "Total"):
                    sales[key] += net
                    profit[key] += net - cost * units
    # Simulate re-delivery of the final batch.
    with (ROOT / "sales.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow("OrderID OrderDate Region Category Units Price Cost DiscountPct".split())
        writer.writerows(rows + rows[-12:])
    print(len(rows), "unique orders")
    for key in sales:
        print(key, sales[key], profit[key], f"{profit[key]/sales[key]:.2%}")


if __name__ == "__main__":
    generate()
