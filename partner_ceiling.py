"""Screen hypothetical financing against a real installed price, in level USD."""
import csv
from itertools import product
from pathlib import Path
from pololu_holdout import results

SITE = {name: value for name, value, unit in results()}
PRICE = 650000  # owner-reported executed purchase


def screen(savings, hurdle, om, grant, share=.70):
    """20 annual end-of-year receipts; grant arrives at installation."""
    annuity = (1 - (1 + hurdle) ** -20) / hurdle
    cost = PRICE * (1 - grant)
    required = (cost / annuity + om) / savings
    npv = (share * savings - om) * annuity - cost
    grant_floor = max(0, 1 - (share * savings - om) * annuity / PRICE)
    return required, npv, grant_floor


def run():
    root = Path(__file__).parent / "results"
    with (root / "partner-ceiling.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow("gross_proxy_usd hurdle om_usd grant assumed_share required_share partner_npv_usd host_annual_usd min_grant_fraction".split())
        for gross, rate, om, grant in product(
            [SITE["observed_change_in_bill_before_minus_after"], SITE["forecast_gross_value"]],
            [.05, .08, .12], [0, 6500, 13000], [0, .30, .50]):
            share, npv, floor = screen(gross, rate, om, grant)
            w.writerow([gross, rate, om, grant, .70, round(share, 4), round(npv),
                        round(.30 * gross), round(floor, 4)])


if __name__ == "__main__":
    run()
