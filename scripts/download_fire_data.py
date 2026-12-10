"""Download the Edmonton Fire Response dataset as GeoJSON.

Source: City of Edmonton Open Data, "Fire Response_Current and Historical"
https://data.edmonton.ca/Emergency-Services/Fire-Response_Current-and-Historical/7hsn-idqi

The portal's own GeoJSON export returns only a small, recent slice. This script
pages through the Socrata API so that every row for the chosen years comes down,
and keeps only the columns the project uses.

Usage (from the repo root):
    python scripts/download_fire_data.py --year 2025      # one year
    python scripts/download_fire_data.py --since 2021     # 2021 to now
    python scripts/download_fire_data.py                  # every year (very large file)

By default the file goes to data/Edmonton_Fire_Response_<years>.geojson.
Read it in a notebook with:
    gdf = gpd.read_file("../data/Edmonton_Fire_Response_2025.geojson")
"""

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "https://data.edmonton.ca/resource/7hsn-idqi"
PAGE_SIZE = 50_000
COLUMNS = [
    "event_number",
    "dispatch_year",
    "dispatch_month",
    "dispatch_dayofweek",
    "dispatch_datetime",
    "event_close_datetime",
    "event_duration_mins",
    "event_type_group",
    "event_description",
    "neighbourhood_id",
    "neighbourhood_name",
    "equipment_assigned",
    "response_code",
    "geometry_point",  # the GeoJSON endpoint needs this column to write each point
]
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def fetch(url: str, retries: int = 3) -> bytes:
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(url, timeout=300) as response:
                return response.read()
        except Exception as error:  # network errors, timeouts, HTTP 5xx
            if attempt == retries:
                raise
            print(f"  request failed ({error}), retry {attempt} of {retries - 1}", file=sys.stderr)
            time.sleep(5 * attempt)
    raise RuntimeError("unreachable")


def query_url(fmt: str, params: dict) -> str:
    return f"{BASE_URL}.{fmt}?{urllib.parse.urlencode(params)}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    years = parser.add_mutually_exclusive_group()
    years.add_argument("--year", type=int, help="download one dispatch year, for example 2025")
    years.add_argument("--since", type=int, help="download from this dispatch year to now, for example 2021")
    parser.add_argument("--output", type=Path, help="path of the .geojson file to write")
    args = parser.parse_args()

    if args.year:
        where, label = f"dispatch_year = '{args.year}'", str(args.year)
    elif args.since:
        where, label = f"dispatch_year >= '{args.since}'", f"{args.since}_onward"
    else:
        where, label = None, "All_Years"
    output = args.output or DATA_DIR / f"Edmonton_Fire_Response_{label}.geojson"

    count_params = {"$select": "count(*)"}
    if where:
        count_params["$where"] = where
    expected = int(json.loads(fetch(query_url("json", count_params)))[0]["count"])
    if expected == 0:
        sys.exit("No rows match that year range.")
    print(f"Rows to download: {expected:,}")

    output.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    offset = 0
    with open(output, "w", encoding="utf-8") as out:
        out.write('{"type": "FeatureCollection", "features": [\n')
        while offset < expected:
            params = {
                "$select": ",".join(COLUMNS),
                "$order": "event_number",  # a stable order so pages do not overlap
                "$limit": PAGE_SIZE,
                "$offset": offset,
            }
            if where:
                params["$where"] = where
            features = json.loads(fetch(query_url("geojson", params)))["features"]
            if not features:
                break
            for feature in features:
                out.write(",\n" if written else "")
                out.write(json.dumps(feature, separators=(",", ":")))
                written += 1
            offset += PAGE_SIZE
            print(f"  {written:,} / {expected:,}")
        out.write("\n]}\n")

    size_mb = output.stat().st_size / 1_000_000
    print(f"Wrote {written:,} features ({size_mb:.0f} MB) to {output}")
    if written != expected:
        print(f"Warning: expected {expected:,} rows. The dataset updates daily, so a small gap is normal.", file=sys.stderr)
    if size_mb > 100:
        print("Warning: GitHub rejects files over 100 MB. Do not commit this file as it is.", file=sys.stderr)


if __name__ == "__main__":
    main()
