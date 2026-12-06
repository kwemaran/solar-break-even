"""Screen three meters using published load shapes and historical energy rates."""
import csv
import math
from pathlib import Path
from commercial_models import compare

ROOT = Path(__file__).parent
ANNUAL = {"water treatment": .244, "administration": .064, "warehouse refrigeration": .072}
# Figure 5: energy-only EUR/kWh. Contracted power is held unchanged.
def rate(hour):
    if 13 <= hour < 23:
        return .109321
    if 1 <= hour < 7:
        return .059067
    return .086337


def study():
    with (ROOT / "studies/granada/profiles.csv").open() as f:
        records = list(csv.DictReader(f))
    weight = 365 / 14
    for meter, fraction in ANNUAL.items():
        rows = [r for r in records if r["meter"] == meter]
        assert len(rows) == 336
        annual = 649800 * fraction
        load_scale = annual / (weight * sum(float(r["approx_kwh"]) for r in rows))
        for kwh in (15000, 30000, 45000):
            shape = []
            for r in rows:
                hour = int(r["hour_of_week"]) % 24 + .5
                start, end = (8, 18) if r["season"] == "winter" else (7, 21)
                phase = (hour - start) / (end - start)
                shape.append(math.sin(math.pi * phase) if 0 < phase < 1 else 0)
            pv_scale = kwh / (weight * sum(shape))
            local = avoided = 0
            for r, sun in zip(rows, shape):
                used = min(float(r["approx_kwh"]) * load_scale, sun * pv_scale) * weight
                local += used
                avoided += used * rate(int(r["hour_of_week"]) % 24)
            assert 0 < local <= min(annual, kwh) + 1e-6
            size = kwh / 1500  # scenario kWp
            results = compare(kwh, local/kwh, avoided/local, .03, 1000*size, 0,
                              12*size, 20, .05, .005, 100*size, .082, 12*size,
                              .9, .10, .09, 8*size, 150*size)
            for agreement, values in results.items():
                yield [meter, round(annual), size, round(local/kwh,4), round(avoided/local,6),
                       agreement, *map(round,values), all(v >= 0 for v in values)]


if __name__ == "__main__":
    with (ROOT / "results/granada.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["meter","annual_load_kwh","kwp","onsite_fraction","avoided_eur_kwh",
                         "agreement","roof_owner_npv","occupant_npv","developer_npv",
                         "subscribers_npv","all_nonnegative_before_eligibility"])
        writer.writerows(study())
