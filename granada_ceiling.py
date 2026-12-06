"""Compare funding ceilings for the same 20 kWp system on three load profiles."""
import csv
from pathlib import Path
from economics import screen
from granada_study import study

QUOTE = 20000


def split_case(local, retail, price):
    """Partner takes 70% of gross energy value and pays all upkeep."""
    args = (price, 0, 240, 20, .05, .005)
    owner, _, _ = screen(30000, local, retail, .03, *args)
    partner, ceiling, _ = screen(30000, local, .7 * retail, .7 * .03, *args)
    host = owner - partner
    return ceiling, partner, host, owner


if __name__ == "__main__":
    with (Path(__file__).parent / "results/granada-ceilings.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow("profile max_price_eur support_at_20000_eur partner_npv host_npv owner_purchase_npv".split())
        for meter, _, size, local, retail, agreement, *_ in study():
            if size == 20 and agreement == "Equipment lease":
                ceiling, partner, host, owner = split_case(local, retail, QUOTE)
                w.writerow([meter, *[round(x, 2) for x in (ceiling, max(0, QUOTE-ceiling), partner, host, owner)]])
