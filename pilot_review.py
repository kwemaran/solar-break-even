"""Audit energy spending and the fee at which an alternative contract breaks even."""
import argparse
import csv
from decimal import Decimal
from pathlib import Path


def review(rows):
    """Sum distinct billing periods. Signed utility entries may include credits."""
    periods = set()
    total = [Decimal(0) for _ in range(3)]
    for row in rows:
        label = row["period"].strip()
        if not label or label in periods:
            raise ValueError("Each billing period needs a unique label.")
        periods.add(label)
        for i, field in enumerate(("baseline_utility", "post_utility", "ppa_payment")):
            value = Decimal(row[field])
            if not value.is_finite():
                raise ValueError("Enter finite billed amounts.")
            total[i] += value
    if not periods:
        raise ValueError("At least one complete row is required.")
    baseline, utility, ppa = total
    return dict(periods=len(periods), baseline=baseline, utility=utility, ppa=ppa,
                post_total=utility + ppa, bill_change=baseline - utility - ppa,
                lease_fee_at_parity=ppa)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bills", type=Path)
    args = parser.parse_args()
    with args.bills.open(newline="") as source:
        for key, value in review(csv.DictReader(source)).items():
            print(f"{key},{value}")
