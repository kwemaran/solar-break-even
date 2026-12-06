"""Demonstrate a held-out invoice gate on a deterministic synthetic flat tariff."""
import calendar
import csv
from pathlib import Path


def decide(actual, replayed, advantage, adverse_swing):
    """Compare same-period host savings with a conservative differential error bound."""
    if len(actual) != 12 or len(replayed) != 12 or sum(actual) <= 0 or adverse_swing < 0:
        raise ValueError("Supply twelve matched bills, positive total spend and a valid uncertainty bound.")
    error = sum(abs(a-b) for a, b in zip(actual, replayed)) / sum(actual)
    if error >= .05:
        return error, "fail bill replay"
    if abs(advantage) <= adverse_swing:
        return error, "withhold ranking"
    return error, "prefer share" if advantage > 0 else "prefer lease"


def example():
    # Fixed hourly shapes, constant USD tariff, instant export settlement, no peak fee.
    actual, replayed = [], []
    advantage = 0
    for month in range(1, 13):
        days = calendar.monthrange(2025, month)[1]
        imports = exports = load = 0
        for hour in range(24):
            demand = 5 if 8 <= hour < 18 else 2
            pv = 7 if 9 <= hour < 16 else 0
            load += days * demand
            imports += days * max(0, demand - pv)
            exports += days * max(0, pv - demand)
        bill = 20 + .20 * imports - .04 * exports
        replayed.append(bill)
        actual.append(bill + 2)  # planted unexplained monthly rider
        gross = 20 + .20 * load - bill
        advantage += 160 - .70 * gross  # lease fee minus share payment
    return actual, replayed, advantage


if __name__ == "__main__":
    actual, replayed, gap = example()
    with (Path(__file__).parent / "results/pilot-example.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month", "synthetic_invoice_usd", "replay_usd"])
        for i, (a, b) in enumerate(zip(actual, replayed), 1):
            w.writerow([i, round(a, 2), round(b, 2)])
    for bound in (10, 100):
        print("Share advantage USD", round(gap, 2), "adverse swing USD", bound,
              "bill error fraction and decision", decide(actual, replayed, gap, bound))
