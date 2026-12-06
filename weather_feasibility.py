"""Replay three PVGIS weather years against Granada meter shapes and historical rates."""
import argparse
import calendar
import csv
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import json
import math
from pathlib import Path
from zoneinfo import ZoneInfo

from commercial_models import compare
from granada_study import ANNUAL, ROOT, rate

URL = ("https://re.jrc.ec.europa.eu/api/v5_3/seriescalc?lat=37.188&lon=-3.607"
       "&startyear=2019&endyear=2021&pvcalculation=1&peakpower=1&loss=14"
       "&angle=20&aspect=0&outputformat=json")


def weather(path):
    """Check hourly continuity and convert the UTC series to local civil time."""
    years = defaultdict(list)
    previous = None
    for row in json.loads(path.read_text())["outputs"]["hourly"]:
        utc = datetime.strptime(row["time"], "%Y%m%d:%H%M").replace(tzinfo=timezone.utc)
        if previous and utc - previous != timedelta(hours=1):
            raise ValueError("Gap or duplicate in PVGIS hourly record")
        previous = utc
        power = float(row["P"])
        if not math.isfinite(power) or power < 0:
            raise ValueError("Invalid PV power")
        years[utc.year].append((utc.astimezone(ZoneInfo("Europe/Madrid")), power / 1000))
    if set(years) != {2019, 2020, 2021}:
        raise ValueError("Expected three complete weather years")
    for year, rows in years.items():
        if len(rows) != (365 + calendar.isleap(year)) * 24:
            raise ValueError("Incomplete weather year")
    return years


def run(path):
    with (ROOT / "studies/granada/profiles.csv").open() as source:
        shapes = {(r["meter"], r["season"], int(r["hour_of_week"])): float(r["approx_kwh"])
                  for r in csv.DictReader(source)}
    for year, hours in weather(path).items():
        for meter, fraction in ANNUAL.items():
            load = []
            for stamp, _ in hours:
                # Assume first plotted day is a working Monday, consistent with office peaks.
                idx = stamp.weekday() * 24 + stamp.hour
                summer = (1 - math.cos((stamp.month-1) * math.pi/6)) / 2
                load.append((1-summer)*shapes[meter,"winter",idx] + summer*shapes[meter,"summer",idx])
            scale = 649800 * fraction / sum(load)
            for size in (10, 20, 30):
                total = local = avoided = 0
                for (stamp, unit_energy), demand in zip(hours, load):
                    solar = size * unit_energy
                    used = min(solar, demand * scale)
                    total += solar
                    local += used
                    avoided += used * rate(stamp.hour)
                for premium in (0, .15):
                    offers = compare(total,local/total,avoided/local,.03,1000*size*(1+premium),
                                     0,12*size,20,.05,.005,100*size,.082,12*size,
                                     .9,.10,.09,8*size,150*size)
                    for name, values in offers.items():
                        yield [year,meter,size,premium,round(total),round(local/total,4),name,
                               *map(round,values),all(v >= 0 for v in values)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pvgis_json", type=Path)
    args = parser.parse_args()
    with (ROOT / "results/weather-feasibility.csv").open("w", newline="") as target:
        writer = csv.writer(target)
        writer.writerow(["weather_year","meter","kwp","capital_cost_premium","pv_kwh",
                         "onsite_fraction","agreement","owner_npv","occupant_npv","developer_npv",
                         "subscriber_npv","all_nonnegative_before_eligibility"])
        writer.writerows(run(args.pvgis_json))
