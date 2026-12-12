import sys

current_product = None
total_revenue = 0

for line in sys.stdin:

    product, revenue = line.strip().split("\t")
    revenue = int(revenue)

    if current_product == product:
        total_revenue += revenue

    else:
        if current_product is not None:
            print(f"{current_product}\t{total_revenue}")

        current_product = product
        total_revenue = revenue

if current_product is not None:
    print(f"{current_product}\t{total_revenue}")
