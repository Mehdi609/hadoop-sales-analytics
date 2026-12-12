#!/usr/bin/env python3
import csv
import sys
from decimal import Decimal, InvalidOperation


def main():
    for line in sys.stdin:
        try:
            row = next(csv.reader([line]))
            if len(row) == 5 and row[0].strip().lower() == "order_date":
                continue
            if len(row) != 5:
                raise ValueError("expected five CSV columns")

            category = row[2].strip()
            if not category or "\t" in category:
                raise ValueError("category must be non-empty and contain no tabs")

            quantity = Decimal(row[3].strip())
            unit_price = Decimal(row[4].strip())
            if not quantity.is_finite() or not unit_price.is_finite():
                raise ValueError("quantity and unit_price must be finite numbers")
            if quantity < 0 or unit_price < 0:
                raise ValueError("quantity and unit_price must be non-negative")

            revenue = quantity * unit_price
            print(f"{category}\t{revenue:f}\t{quantity:f}")
        except (csv.Error, InvalidOperation, ValueError, StopIteration) as error:
            print(f"Skipping malformed CSV record: {error}", file=sys.stderr)


if __name__ == "__main__":
    main()
