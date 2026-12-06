"""Isolate contract risk by changing one synthetic month at a time (USD)."""
import csv
from pathlib import Path
from partner_ceiling import PRICE, SITE


def cases():
    # Scale a synthetic normal month to annual site summaries.
    gross = SITE["observed_change_in_bill_before_minus_after"] / 12
    output = SITE["holdout_generation_reported"] / 12
    for name, production, bill_value, delayed_credit, peak_kw in [
        ("normal", 1, 1, 0, 0), ("cloud", .35, .35, 0, 0),
        ("closure_credit_banked", 1, .65, 1800, 0),
        ("bank_released", 1, 1, -1800, 0),
        ("peak_persists", 1, 1, 0, 100),
    ]:
        # October printed demand + facility rates; perturb peak savings only.
        benefit = gross * bill_value - delayed_credit - peak_kw * (5 + 3.80)
        for agreement, payment, expense in [
            ("no solar", 0, 0), ("purchase", 0, 6500 / 12),
            ("fixed lease", 3000, 0), ("all-output PPA", .08 * output * production, 0),
            ("realized savings share", .70 * max(0, benefit), 0),
        ]:
            host = 0 if agreement == "no solar" else benefit - payment - expense
            provider = agreement in ("fixed lease", "all-output PPA", "realized savings share")
            cash = payment - 6500 / 12 if provider else None
            yield [name, agreement, round(host, 2), round(cash, 2) if provider else "",
                   PRICE if agreement == "purchase" else 0]
        yield [name, "community solar (eligibility and quote missing)", "", "", ""]


if __name__ == "__main__":
    path = Path(__file__).parent / "results/monthly-settlement-stress.csv"
    with path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["synthetic_month", "agreement", "host_operating_savings_usd",
                         "partner_cash_after_om_before_capital_usd", "host_upfront_usd"])
        writer.writerows(cases())
