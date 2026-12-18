"""Normalize a contact export; keep questionable rows in an exceptions file."""
import csv
import json
import re
from pathlib import Path

def run(source, out):
    keys = ["name", "email", "phone"]
    seen = set()
    totals = dict(processed=0, kept=0, modified_kept=0, duplicates=0, incomplete=0, flagged=0)
    outputs = ("clean.csv", "issues.csv", "summary.json")
    if source.resolve() in {(out / name).resolve() for name in outputs}:
        raise ValueError("Output files must not overwrite the source.")
    with source.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = [name.strip().lower() for name in (reader.fieldnames or [])]
        if len(headers) != len(keys) or set(headers) != set(keys):
            raise ValueError("Expected columns: name,email,phone")
        reader.fieldnames = headers
        out.mkdir(parents=True, exist_ok=True)
        with (out / outputs[0]).open("w", encoding="utf-8", newline="") as good, (out / outputs[1]).open("w", encoding="utf-8", newline="") as bad:
            clean = csv.writer(good)
            issues = csv.writer(bad)
            clean.writerow(keys)
            issues.writerow(["row", "reason"])
            for i, row in enumerate(reader, 2):
                totals["processed"] += 1
                if None in row or any(v is None for v in row.values()):
                    totals["flagged"] += 1
                    issues.writerow([i, "wrong number of fields"])
                    continue
                name, email, phone = (row[k].strip() for k in keys)
                name = " ".join(name.split())
                email = email.lower()
                phone = re.sub(r"[\s().-]", "", phone)
                if not email or not name:
                    totals["incomplete"] += 1
                if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                    reason = "missing or malformed email"
                elif not name:
                    reason = "missing name"
                elif phone and not re.fullmatch(r"\+?[0-9]{7,15}", phone):
                    reason = "malformed phone"
                elif email in seen:
                    totals["duplicates"] += 1
                    reason = "duplicate email"
                else:
                    seen.add(email)
                    clean.writerow([name, email, phone])
                    totals["kept"] += 1
                    totals["modified_kept"] += [name, email, phone] != [row[k] for k in keys]
                    continue
                totals["flagged"] += 1
                issues.writerow([i, reason])
    (out / outputs[2]).write_text(json.dumps(totals, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    try:
        run(a.source, a.output)
    except (ValueError, OSError, csv.Error) as exc:
        p.error(str(exc))
