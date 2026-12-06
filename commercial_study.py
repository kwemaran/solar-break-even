"""Write illustrative building comparisons to stdout as CSV."""
import csv
import sys
from commercial_models import compare


def main():
    writer = csv.writer(sys.stdout)
    writer.writerow(["building", "onsite_fraction", "subscribed_fraction", "agreement",
                     "roof_owner_npv", "occupant_npv", "developer_npv", "subscribers_npv"])
    for name, share, enrolled in [("Dry warehouse", .2, .9), ("Refrigerated warehouse", .9, .9),
                                  ("Shopping centre", .65, .9), ("Factory", .8, .9),
                                  ("Dry warehouse, weak enrollment", .2, .4)]:
        rows = compare(700000, share, .18, .04, 850000, 0, 10000, 20, .05, .005,
                       85000, .14, 8000, enrolled, .18, .16, 5000, 50000)
        for agreement, values in rows.items():
            writer.writerow([name, share, enrolled, agreement, *map(round, values)])


if __name__ == "__main__":
    main()
