"""Check published Pololu invoices from printed quantities and rates (USD)."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).parent


def cents(value):
    return value.quantize(D(".01"), rounding=ROUND_HALF_UP)


def reconstruct(row):
    """Use net billed energy for commodity charges and delivered energy for riders."""
    v = {k: D(x) for k, x in row.items() if k != "period"}
    subtotal = v["basic"]
    for quantity, rates in [
        ("net", ["energy", "deferred"]), ("kw", ["demand", "facility"]),
        ("delivered", ["green", "renewable", "efficiency", "disaster", "solar"]),
        ("reactive", ["pf"]),
    ]:
        for rate in rates:
            subtotal += cents(v[quantity] * v[rate])
    fee = cents(subtotal * D(".05"))
    universal = cents(v["delivered"] * D(".00039"))
    universal += cents(v["extra_universal_kwh"] * D(".00039"))
    return subtotal + fee + universal


def replay():
    with (ROOT / "studies/pololu-invoice-inputs.csv").open() as f:
        for row in csv.DictReader(f):
            bill = reconstruct(row)
            observed = D(row["observed"])
            yield row["period"], bill, observed, bill - observed


if __name__ == "__main__":
    with (ROOT / "results/pololu-invoices.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["period", "replayed_usd", "invoice_usd", "error_usd"])
        writer.writerows(replay())
