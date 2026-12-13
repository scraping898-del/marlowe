import csv
import sys
strict = "--strict" in sys.argv
errors, warnings = [], []
seen = set()
with open("data/stock.csv", newline="") as f:
  for line, row in enumerate(csv.DictReader(f), start=2):
    item, count, reorder = row["item"], int(row["count"]), int(row["reorder_at"])
    if item in seen:
      errors.append((line, f"{item} is listed twice"))
    seen.add(item)
    if count < 0:
      errors.append((line, f"{item} has a negative count of {count}"))
    elif count < reorder: 
      warnings.append((line, f"{item} is at {count}, below its reorder level of {reorder}"))

if strict: 
  errors, warnings = errors + warnings, []
for line, msg in errors:
  print(f"::error file=data/stock.csv,line={line}::{msg}")
for line, msg in warnings:
  print(f"::warning file=data/stock.csv,line={line}::{msg}")
with open("report.md", "w") as f:
  f.write(f"Stock audit: {len(errors)} errors, {len(warnings)} warnings\n\n")
  for line, msg in errors + warnings:
    f.write(f"- line {line}: {msg}\n")
sys.exit(1 if errors else 0)

    
