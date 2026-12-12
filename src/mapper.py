
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:

    if not row or row[0] == "id":
        continue

    product = row[1]
    quantity = int(row[3])
    unit_price = int(row[4])

    revenue = quantity * unit_price

    print(f"{product}\t{revenue}")
