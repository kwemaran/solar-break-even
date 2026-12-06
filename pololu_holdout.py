"""Retrospective first-year check of the owner's pre-install purchase assumptions."""
import csv
from pathlib import Path
from economics import screen

ROOT = Path(__file__).parent


def gross_value(kwh):
    # Owner assumed the same ten-cent value for every generated kWh.
    # With zero annual expenses/discount, one-year price ceiling equals gross value.
    _, ceiling, _ = screen(kwh, 1, .10, .10, 650000, 0, 0, 1, 0, 0)
    return round(ceiling)


def results():
    forecast = 500000
    reported = 461000
    corrected = reported + 25000  # owner's allowance for missing June telemetry
    baseline_bill = 66719
    later_bill = 17607
    bill_change = baseline_bill - later_bill
    return [
        ("pre_install_generation_target", forecast, "kWh"),
        ("holdout_generation_reported", reported, "kWh"),
        ("holdout_generation_with_owner_gap_estimate", corrected, "kWh"),
        ("corrected_minus_target", corrected - forecast, "kWh"),
        ("signed_error_pct_of_target", round(100 * (corrected / forecast - 1), 2), "%"),
        ("forecast_gross_value", gross_value(forecast), "USD"),
        ("reported_output_at_frozen_price", gross_value(reported), "USD"),
        ("gap_adjusted_output_at_frozen_price", gross_value(corrected), "USD"),
        ("prior_12_months_utility_bill", baseline_bill, "USD"),
        ("holdout_12_months_utility_bill", later_bill, "USD"),
        ("observed_change_in_bill_before_minus_after", bill_change, "USD"),
        ("reported_net_grid_usage", 38206, "kWh"),
        ("estimated_total_site_load", corrected + 38206, "kWh"),
    ]


if __name__ == "__main__":
    with (ROOT / "results/pololu-holdout.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["metric", "value", "unit"])
        writer.writerows(results())
