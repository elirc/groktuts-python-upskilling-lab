import csv
from pathlib import Path

def process_expenses(path: Path):
    with path.open() as f:
        reader = csv.DictReader(f)
        return [row for row in reader if float(row["amount"]) > 50]

print("ETL pattern example")
