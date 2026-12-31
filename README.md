# Tap In, Tap Out

A flow map of Namma Metro trips in Bengaluru. It shows where riders tap in, where they tap out, and how the city moves between 83 stations. There is also a kids' page, for curious explorers aged 10 and up.

**[Open the map](https://soniadas123.github.io/tap-in-tap-out/)** | **[Open the kids' page](https://soniadas123.github.io/tap-in-tap-out/kids.html)**

<a href="https://soniadas123.github.io/tap-in-tap-out/"><img src="assets/map-majestic.png" width="100%" alt="The main map with Majestic station selected. Curved lines spread from Majestic to stations across Bengaluru, thicker and redder where more people travel. A panel lists where its riders go and where they come from."></a>

## What you can explore

**The main map**
- Tap a station to see only its trips, and where its riders go.
- See five charts on rush hours, the busiest stations, trip length, the busiest links and the Yellow Line's first week.
- Open a poster version for sharing and print.

**The kids' page**
- Eleven small missions about data, maps and getting around the city.
- Every station is a train. Busier stations have bigger trains.
- Switch between two real days: Monday 18 August 2025, a school day, and Sunday 17 August 2025.

## Data

- **Trips:** BMRCL station-to-station ridership, obtained through RTI and compiled by [Vonter](https://github.com/Vonter/bmrcl-ridership-hourly). Shared under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
- **Station locations and basemap:** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)
- **City boundary:** GBA wards delimitation 2025, [OpenCity](https://data.opencity.in/dataset/gba-wards-delimitation-2025)

The main map shows an average of 8 days, 11 to 18 August 2025. The kids' page shows two single days, so its numbers are different. One week is a short window, and it includes Independence Day.

## What is in this repository

| Path | What it is |
|---|---|
| `docs/` | The website, published with GitHub Pages |
| `docs/index.html` | The main map, charts and poster |
| `docs/kids.html` | The kids' page |
| `docs/metro-data.js` | Average daily trips between stations |
| `docs/metro-days.js` | Trips on the two single days |
| `scripts/make_kids_days.py` | Makes `metro-days.js` from the ridership data |

## Run it on your computer

The site is plain HTML and JavaScript with [Leaflet](https://leafletjs.com). There is nothing to build.

```
python -m http.server 8000 --directory docs
```

Then open http://localhost:8000

To remake the two-day data, download `stationpair-hourly.parquet` from [bmrcl-ridership-hourly](https://github.com/Vonter/bmrcl-ridership-hourly) into a `data/` folder. In a Python environment with pandas and pyarrow, run:

```
python scripts/make_kids_days.py
```

## Credits

Made by [Sonia Das](https://soniadas123.github.io/soniadas/) ([@soniadas123](https://github.com/soniadas123)). The map design follows Jenny et al. (2018), "Design principles for origin-destination flow maps".
