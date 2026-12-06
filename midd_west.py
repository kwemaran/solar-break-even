"""Audit the district's 2021–22 PPA budget, in whole US dollars."""
import csv
from pathlib import Path

projected_grid = 630000
ppa_paid = 358550
grid_paid = 297548
certificates_received = 106646
required_revenue = ppa_paid + grid_paid - projected_grid

if __name__ == "__main__":
    path = Path(__file__).parent / "results/midd-west.csv"
    with path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["certificate_revenue_usd", "net_savings_vs_projection_usd"])
        for revenue in [0, required_revenue, certificates_received]:
            writer.writerow([revenue, revenue - required_revenue])
