#!/usr/bin/env python3
import sys
from decimal import Decimal, InvalidOperation


def emit(category, revenue, quantity):
    if category is not None:
        print(f"{category}\t{revenue:f}\t{quantity:f}")


def main():
    current_category = None
    revenue_total = Decimal(0)
    quantity_total = Decimal(0)

    for line in sys.stdin:
        try:
            category, revenue, quantity = line.rstrip("\n").split("\t", 2)
            revenue = Decimal(revenue)
            quantity = Decimal(quantity)
            if not category or not revenue.is_finite() or not quantity.is_finite():
                raise ValueError("invalid category or non-finite value")
        except (InvalidOperation, ValueError) as error:
            print(f"Skipping malformed mapper output: {error}", file=sys.stderr)
            continue

        if category != current_category:
            emit(current_category, revenue_total, quantity_total)
            current_category = category
            revenue_total = Decimal(0)
            quantity_total = Decimal(0)

        revenue_total += revenue
        quantity_total += quantity

    emit(current_category, revenue_total, quantity_total)


if __name__ == "__main__":
    main()
