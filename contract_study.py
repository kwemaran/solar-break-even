"""Run a monthly, unlevered shared-savings feasibility screen in real rupees."""
import argparse
import csv
import json
from pathlib import Path

from shared_savings import settle


def evaluate(c, yield_factor=1, export_factor=1):
    """Use the largest partner share compatible with the school's retention target."""
    partner_share = 1 - c["school_min_share"]
    if not 0 <= partner_share <= 1 or not 0 <= c["grant"] <= c["capital_cost"]:
        raise ValueError("Check the retention fraction and grant.")
    if len(c["monthly_generation"]) != 12 or len(c["monthly_self_use"]) != 12:
        raise ValueError("Provide twelve monthly generation and self-use inputs.")
    if c["years"] < 1 or c["real_return"] < 0 or not 0 <= c["degradation"] <= 1:
        raise ValueError("Check term, return and degradation.")
    if min(c["annual_upkeep"], c["replacement_cost"], yield_factor, export_factor) < 0:
        raise ValueError("Costs and scenario factors must be nonnegative.")
    pool = 0
    costs = c["capital_cost"] - c["grant"]
    school_first_year = 0
    worst_school_month = float("inf")
    for month in range(1, 12 * c["years"] + 1):
        idx = (month - 1) % 12
        age = (month - 1) // 12
        kwh = c["monthly_generation"][idx] * yield_factor * (1 - c["degradation"]) ** age
        used = kwh * c["monthly_self_use"][idx]
        savings, _, retained = settle(used, kwh - used, c["import_rate"],
                                      c["export_rate"] * export_factor,
                                      c["monthly_extra_charge"], partner_share)
        discount = (1 + c["real_return"]) ** (month / 12)
        expense = c["annual_upkeep"] / 12
        if month == 12 * c["replacement_year"]:
            expense += c["replacement_cost"]
        costs += expense / discount
        pool += max(0, savings) / discount
        worst_school_month = min(worst_school_month, retained)
        if month <= 12:
            school_first_year += retained
    npv = partner_share * pool - costs
    return dict(required_partner_pct=round(100 * costs / pool, 2) if pool else None,
                allowed_partner_pct=round(100 * partner_share, 2), partner_npv=round(npv),
                extra_grant_needed=round(max(0, -npv)), school_year_one=round(school_first_year),
                worst_school_month=round(worst_school_month),
                passes=npv >= 0 and worst_school_month >= 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assumptions", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    config = json.loads(args.assumptions.read_text())
    scenarios = [("base", 1, 1), ("lower generation", .8, 1),
                 ("unpaid exports", 1, 0), ("combined", .8, 0)]
    with args.output.open("w", newline="") as target:
        for index, (name, generation, exports) in enumerate(scenarios):
            row = dict(scenario=name, **evaluate(config, generation, exports))
            if index == 0:
                writer = csv.DictWriter(target, fieldnames=row)
                writer.writeheader()
            writer.writerow(row)
