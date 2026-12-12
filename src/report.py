#!/usr/bin/env python3
import sys
from pathlib import Path

import pandas as pd


def main():
    if len(sys.argv) != 3:
        raise SystemExit(f"Usage: {sys.argv[0]} <reducer-output> <report.csv>")

    input_path, output_path = map(Path, sys.argv[1:])
    columns = ["category", "total_revenue", "total_quantity"]
    if input_path.stat().st_size:
        data = pd.read_csv(
            input_path,
            sep="\t",
            header=None,
            names=columns,
            dtype={"category": "string"},
        )
    else:
        data = pd.DataFrame(columns=columns)

    if not data.empty:
        data["total_revenue"] = pd.to_numeric(data["total_revenue"], errors="raise")
        data["total_quantity"] = pd.to_numeric(data["total_quantity"], errors="raise")
        revenue_total = data["total_revenue"].sum()
        data["revenue_share_pct"] = (
            data["total_revenue"] * 100 / revenue_total if revenue_total else 0
        )
        data = data.sort_values("total_revenue", ascending=False)
    else:
        data["revenue_share_pct"] = pd.Series(dtype="float64")

    data[["category", "total_quantity", "total_revenue", "revenue_share_pct"]].to_csv(
        output_path, index=False
    )


if __name__ == "__main__":
    main()
