"""Check a product CSV against explicit, small catalog-import rules."""
import csv
import re
from collections import Counter
from pathlib import Path

def run(source, out):
    with source.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        keys = ["sku", "name", "price", "stock"]
        if reader.fieldnames != keys:
            raise ValueError("Expected columns: sku,name,price,stock")
        rows = list(reader)
    shaped = lambda row: None not in row and all(x is not None for x in row.values())
    counts = Counter(row["sku"].strip().upper() for row in rows if shaped(row) and row["sku"].strip())
    out.mkdir(parents=True, exist_ok=True)
    with (out/"ready.csv").open("w", encoding="utf-8", newline="") as good, (out/"issues.csv").open("w", encoding="utf-8", newline="") as bad:
        clean, issues = csv.writer(good), csv.writer(bad)
        clean.writerow(keys)
        issues.writerow(["row", "sku", "reason"])
        for i, row in enumerate(rows, 2):
            if not shaped(row):
                issues.writerow([i, "", "wrong number of fields"])
                continue
            sku, name, price, stock = (row[k].strip() for k in keys)
            sku = sku.upper()
            reasons = []
            if not re.fullmatch(r"[A-Z0-9][A-Z0-9_-]*", sku):
                reasons.append("invalid SKU")
            if counts[sku] > 1:
                reasons.append("duplicate SKU")
            if not name:
                reasons.append("missing name")
            if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", price):
                reasons.append("invalid price")
            if not re.fullmatch(r"[0-9]+", stock):
                reasons.append("invalid stock")
            if reasons:
                issues.writerow([i, sku, "; ".join(reasons)])
            else:
                clean.writerow([sku, name, price, stock])

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    if a.source.resolve() in {(a.output / x).resolve() for x in ("ready.csv", "issues.csv")}:
        p.error("Output files must not overwrite the source.")
    run(a.source, a.output)
