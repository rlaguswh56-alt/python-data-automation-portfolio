"""Summarize rows by ISO week and channel using integer cents."""
import csv
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

def run(source, out):
    groups = defaultdict(lambda: [0, 0])
    with source.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        if next(reader, []) != ["date", "channel", "net_cents"]:
            raise ValueError("Expected columns: date,channel,net_cents")
        for n, row in enumerate(reader, 2):
            if len(row) != 3 or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", row[0]) or not row[1].strip() or not re.fullmatch(r"-?[0-9]{1,12}", row[2]):
                raise ValueError(f"Invalid sales row {n}")
            try:
                year, week, _ = date.fromisoformat(row[0]).isocalendar()
            except ValueError as e:
                raise ValueError(f"Invalid date in sales row {n}") from e
            group = groups[(year, week, row[1].strip().lower())]
            group[0] += 1
            group[1] += int(row[2])
    if out.resolve() == source.resolve():
        raise ValueError("Output must not overwrite the source.")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["iso_week", "channel", "line_count", "net_cents"])
        for (year, week, channel), (count, net) in sorted(groups.items()):
            writer.writerow([f"{year}-W{week:02d}", channel, count, net])

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    run(a.source, a.output)
