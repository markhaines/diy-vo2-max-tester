"""Total each design in parts.csv. Usage: python3 costs/total.py

The last columns of parts.csv are designs; each cell is a quantity. To cost a new idea, add a row or a column and run again.
Basis: P paid, S seen on the seller's page, X search extract (check it), E estimate.
Once ordered: set unit_gbp to the price paid, basis to P, and fill in ordered and due (latest date). Fill in received when it arrives.
"""
import csv
import pathlib

with open(pathlib.Path(__file__).with_name("parts.csv"), newline="") as f:
    rows = list(csv.DictReader(f))
designs = list(rows[0])[8:]
total = lambda d, keep=lambda r: True: sum(float(r["unit_gbp"]) * float(r[d]) for r in rows if keep(r))

print(f"{'GBP inc VAT':20}" + "".join(f"{d:>20}" for d in designs))
for g in dict.fromkeys(r["group"] for r in rows):
    print(f"{g:20}" + "".join(f"{total(d, lambda r: r['group'] == g):20.2f}" for d in designs))
print(f"{'TOTAL':20}" + "".join(f"{total(d):20.2f}" for d in designs))
print(f"{'Paid so far':20}" + "".join(f"{total(d, lambda r: r['basis'] == 'P'):20.2f}" for d in designs))
print(f"{'Still to buy':20}" + "".join(f"{total(d, lambda r: r['basis'] != 'P'):20.2f}" for d in designs))
print(f"{'of which estimated':20}" + "".join(f"{total(d, lambda r: r['basis'] == 'E'):20.2f}" for d in designs))

for r in rows:
    assert (r["basis"] == "P") == bool(r["ordered"]), f"{r['item']}: a paid part needs an ordered date, and the reverse"
    if r["ordered"]:
        state = f"received {r['received']}" if r["received"] else f"due by {r['due']}"
        print(f"\n{r['item']}: £{r['unit_gbp']}, ordered {r['ordered']}, {state}", end="")
print()
