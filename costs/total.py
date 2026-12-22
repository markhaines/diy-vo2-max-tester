"""Total each design in parts.csv. Usage: python3 costs/total.py

The last columns of parts.csv are designs; each cell is a quantity. To cost a new idea, add a row or a column and run again.
Basis: S seen on the seller's page, X search extract (check it), E estimate.
"""
import csv
import pathlib

with open(pathlib.Path(__file__).with_name("parts.csv"), newline="") as f:
    rows = list(csv.DictReader(f))
designs = list(rows[0])[5:]
total = lambda d, keep=lambda r: True: sum(float(r["unit_gbp"]) * float(r[d]) for r in rows if keep(r))

print(f"{'GBP inc VAT':20}" + "".join(f"{d:>20}" for d in designs))
for g in dict.fromkeys(r["group"] for r in rows):
    print(f"{g:20}" + "".join(f"{total(d, lambda r: r['group'] == g):20.2f}" for d in designs))
print(f"{'TOTAL':20}" + "".join(f"{total(d):20.2f}" for d in designs))
print(f"{'of which estimated':20}" + "".join(f"{total(d, lambda r: r['basis'] == 'E'):20.2f}" for d in designs))
