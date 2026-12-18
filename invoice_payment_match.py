"""Compare invoice totals and payments by exact invoice ID, without guessing."""
import csv
import re
from collections import defaultdict
from pathlib import Path

def load(path, header):
    result = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        if next(reader, []) != header:
            raise ValueError(f"{path.name}: expected {','.join(header)}")
        for n, row in enumerate(reader, 2):
            if len(row) != len(header) or not row[0].strip() or not re.fullmatch(r"[0-9]{1,12}", row[1]):
                raise ValueError(f"{path.name}: invalid row {n}")
            result[row[0].strip()].append(int(row[1]))
    return result

def run(invoices, payments, out):
    expected = load(invoices, ["invoice_id", "invoice_cents"])
    paid = load(payments, ["invoice_id", "payment_cents"])
    if out.resolve() in {p.resolve() for p in (invoices, payments)}:
        raise ValueError("Output must not overwrite an input.")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["invoice_id", "invoice_cents", "paid_cents", "outstanding_cents", "status"])
        for key in sorted(expected.keys() | paid.keys()):
            invoice, payment = expected[key], paid[key]
            total = sum(payment)
            if len(invoice) != 1:
                writer.writerow([key, "", total, "", "duplicate_invoice" if invoice else "unknown_invoice"])
                continue
            due = invoice[0] - total
            status = "matched" if due == 0 else "overpaid" if due < 0 else "partial" if payment else "unpaid"
            writer.writerow([key, invoice[0], total, due, status])

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("invoices", type=Path)
    p.add_argument("payments", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    run(a.invoices, a.payments, a.output)
