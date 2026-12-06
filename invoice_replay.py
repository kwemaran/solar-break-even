"""Check published Pololu invoices from printed quantities and rates (USD)."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).parent


def cents(value):
    return value.quantize(D(".01"), rounding=ROUND_HALF_UP)


def charge_subtotal(row):
    """Use net billed energy for commodity charges and delivered energy for riders."""
    v = {k: D(x) for k, x in row.items() if k not in ("period", "observed")}
    subtotal = v["basic"]
    for quantity, rates in [
        ("net", ["energy", "deferred"]), ("kw", ["demand", "facility"]),
        ("delivered", ["green", "renewable", "efficiency", "disaster", "solar"]),
        ("reactive", ["pf"]),
    ]:
        for rate in rates:
            subtotal += cents(v[quantity] * v[rate])
    return subtotal


def reconstruct(rows):
    subtotal = sum(charge_subtotal(row) for row in rows)
    fee = cents(subtotal * D(".05"))
    universal = cents(sum(D(r["delivered"]) for r in rows) * D(".00039"))
    universal += cents(sum(D(r["extra_universal_kwh"]) for r in rows) * D(".00039"))
    return subtotal + fee + universal


def replay():
    with (ROOT / "studies/pololu-invoice-inputs.csv").open() as f:
        periods = {}
        for row in csv.DictReader(f):
            periods.setdefault(row["period"], []).append(row)
        for period, rows in periods.items():
            bill = reconstruct(rows)
            observed = D(rows[0]["observed"])
            yield period, bill, observed, bill - observed


if __name__ == "__main__":
    with (ROOT / "results/pololu-invoices.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["period", "replayed_usd", "invoice_usd", "error_usd"])
        writer.writerows(replay())
