"""Make metro-days.js for the kids' page: trips between stations on two real days.

Data: BMRCL via RTI, compiled by Vonter (github.com/Vonter/bmrcl-ridership-hourly), ODbL 1.0.
Run from the project folder:  python scripts/make_kids_days.py
"""
import json
from pathlib import Path

import pandas as pd

SITE = Path("tap-in-tap-out-netlify/netlify_site")
DAYS = {"school": "2025-08-18", "sunday": "2025-08-17"}

# 1. Read the hourly trips and leave out trips that start and end at the same station
trips = pd.read_parquet("data/stationpair-hourly.parquet")
trips = trips[trips["Origin Station"] != trips["Destination Station"]]

# 2. Give each station the same number it has in metro-data.js
lines = (SITE / "metro-data.js").read_text(encoding="utf-8").splitlines()
site = json.loads(next(l for l in lines if l.startswith("const D = "))[10:].strip().rstrip(";"))
number = {station[1]: i for i, station in enumerate(site["stations"])}
trips["a"] = trips["Origin Station"].map(number)
trips["b"] = trips["Destination Station"].map(number)
assert trips[["a", "b"]].notna().all().all(), "a station name does not match"

# 3. Add up the hours, so there is one count per day for each pair of stations
daily = trips.groupby(["Date", "a", "b"])["Ridership"].sum()

# 4. Check: the 8-day average must match the numbers the main page already uses
average = daily.loc["2025-08-11":"2025-08-18"].groupby(["a", "b"]).sum() / 8
old = pd.Series({(a, b): v for a, b, v in site["pairs"]})
gap = (average.reindex(old.index) - old).abs().max()
print(f"largest gap from the main page: {gap:.3f} trips a day, over {len(old)} pairs")
assert gap < 0.06, "the average does not match metro-data.js"

# 5. Write the two days
out = {day: [[int(a), int(b), int(v)] for (a, b), v in daily.loc[date].items() if v > 0] for day, date in DAYS.items()}
(SITE / "metro-days.js").write_text(
    "// Trips between Namma Metro stations on two real days: Monday 18 and Sunday 17 August 2025. Used by kids.html.\n"
    "// Data: BMRCL via RTI, compiled by Vonter, Open Database License (ODbL) 1.0. Each entry: [from, to, trips].\n"
    f"const DAYS = {json.dumps(out, separators=(',', ':'))};\n", encoding="utf-8", newline="\n")
for day, rows in out.items():
    print(day, DAYS[day], f"{sum(r[2] for r in rows):,} trips, {len(rows):,} pairs")
