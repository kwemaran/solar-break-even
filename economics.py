"""Screen a cash purchase under a flat energy tariff, in today's money."""
import math


def screen(annual_kwh, self_use, retail, export, quote, grant, upkeep,
           years, discount, degradation):
    values = (annual_kwh, self_use, retail, export, quote, grant, upkeep,
              years, discount, degradation)
    if any(not math.isfinite(v) or v < 0 for v in values):
        raise ValueError("Enter finite, nonnegative amounts.")
    if max(self_use, degradation) > 1 or grant > quote or int(years) != years or not 1 <= years <= 100:
        raise ValueError("Check fractions, grant and project life.")

    year_one = annual_kwh * (self_use * retail + (1 - self_use) * export)
    cash = grant - quote
    payback = 0 if cash == 0 else None
    for year in range(1, int(years) + 1):
        net = year_one * (1 - degradation) ** (year - 1) - upkeep
        cash += net / (1 + discount) ** year
        if payback is None and cash >= 0:
            payback = year
    return cash, quote + cash, payback


def viable_share_range(export_only_npv, onsite_only_npv):
    """Return inclusive self-use fractions that cover costs, or None."""
    if min(export_only_npv, onsite_only_npv) >= 0:
        return 0.0, 1.0
    if max(export_only_npv, onsite_only_npv) < 0:
        return None
    # Each kWh shifted from exports to on-site use changes value equally.
    crossing = -export_only_npv / (onsite_only_npv - export_only_npv)
    if onsite_only_npv > export_only_npv:
        return crossing, 1.0
    return 0.0, crossing
