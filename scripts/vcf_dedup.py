import csv
import sys

seen = set()
dups = 0
for idx, row in enumerate(csv.reader(sys.stdin), 1):
    if idx > 5000:
        break
    key = tuple(c.strip().lower() for c in row[:2])
    if key in seen:
        dups += 1
        print(f"duplicate:{idx}:{key}", file=sys.stderr)
    seen.add(key)
sys.exit(1 if dups else 0)