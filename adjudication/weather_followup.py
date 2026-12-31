"""Check published weather geometry and day aggregation from a pinned ERA5 mirror."""

import argparse
import calendar
import csv
from datetime import datetime, timedelta
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import sys

import icechunk
import numpy as np
import shapefile
import xarray as xr


SNAPSHOT = "VKGPX45BPEQJMVZZXZEG"
MONTHS = ("2014-01", "2018-02", "2020-01", "2022-01", "2022-07", "2023-02", "2019-11")
FILES = {
    "gadm36_IND_1.shp": "566eb606609e1688e621ed649242f43f7aab60a0aa553be64803962261ccf00c",
    "gadm36_IND_1.dbf": "84c60598c98cdbb310d2c308d9aa640fae6ef8391224cf1fb715b60a453fe89b",
    "india_states_fixed.shp": "dd9004713333b65288ccaf0a4d27e71a578eb8d75d7c71a1aad038f003d1a9f8",
    "india_states_fixed.dbf": "b02465042b8a96ce1fd21f061e045a6ce399143de5bc2e9ec70fc87439dc8361",
}
WEATHER_SHA = "c222ca1a277b2b9808a3611463431454674ac4c2aa13be6da676e7e4e57a5fb8"


def checked_bytes(path, expected):
    content = path.read_bytes()
    assert hashlib.sha256(content).hexdigest() == expected, path.name
    return content


def shape(directory, name, state):
    layer = shapefile.Reader(str(directory / name), encoding="latin1")
    matches = [item.shape for item in layer.iterShapeRecords()
               if any(isinstance(value, str) and value.startswith(state) for value in item.record)]
    assert len(matches) == 1, (name, state, len(matches))
    return matches[0]


def inside(lon, lat, shape_record):
    points = np.asarray(shape_record.points)
    parts = [*shape_record.parts, len(points)]
    result = np.zeros(lon.shape, dtype=bool)
    for start, stop in zip(parts, parts[1:]):
        ring = points[start:stop]
        for a, b in zip(ring, np.roll(ring, 1, axis=0)):
            if a[1] == b[1]:
                continue
            crossing = ((a[1] > lat) != (b[1] > lat)) & (
                lon < a[0] + (lat - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            )
            result ^= crossing
    return result


def statistics(published, reconstructed):
    residual = reconstructed - published
    return {
        "mean_C": round(float(np.mean(reconstructed)), 5),
        "bias_K": round(float(np.mean(residual)), 5),
        "rmse_K": round(float(np.sqrt(np.mean(residual**2))), 5),
        "residual_sd_K": round(float(np.std(residual)), 5),
    }


def compare(cube, masks, first, count, observations):
    # Include the six UTC hours preceding local midnight's first date.
    begin = first - timedelta(hours=6)
    end = first + timedelta(days=count, hours=-1)
    window = cube.sel(valid_time=slice(begin, end)).transpose("valid_time", "latitude", "longitude")
    expected_time = np.arange(np.datetime64(begin, "h"), np.datetime64(end, "h") + np.timedelta64(1, "h"))
    assert np.array_equal(window.valid_time.values, expected_time)
    data = window.values
    assert data.shape == (count*24 + 6, *next(iter(masks.values())).shape)
    indices = np.arange(count)[:, None] * 24 + np.arange(24)
    published = np.array([observations[(first + timedelta(days=i)).date().isoformat()] for i in range(count)])
    output = {"published_mean_C": round(float(published.mean()), 5), "days": count, "cases": {}}
    for key, weights in masks.items():
        selected = weights > 0
        hourly = np.average(data[:, selected], axis=1, weights=weights[selected]) - 273.15
        assert np.isfinite(hourly).all()
        utc = hourly[indices + 6].mean(axis=1)
        ist = (hourly[indices] + hourly[indices + 1]).mean(axis=1) / 2
        output["cases"][key] = {
            "points": int(selected.sum()), "UTC": statistics(published, utc), "IST": statistics(published, ist)
        }
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("weather_csv", type=Path)
    parser.add_argument("geometry_dir", type=Path)
    parser.add_argument("--months", nargs="+", choices=MONTHS, default=MONTHS)
    args = parser.parse_args()
    for filename, digest in FILES.items():
        checked_bytes(args.geometry_dir / filename, digest)
    rows = csv.DictReader(checked_bytes(args.weather_csv, WEATHER_SHA).decode().splitlines())
    observations = {r["date"]: float(r["2m_temperature_mean"]) - 273.15 for r in rows if r["2m_temperature_mean"]}

    storage = icechunk.s3_storage(bucket="earthmover-icechunk-era5", prefix="icechunkV2",
                                  region="us-east-1", anonymous=True)
    session = icechunk.Repository.open(storage).readonly_session(snapshot_id=SNAPSHOT)
    source = xr.open_zarr(session.store, group="single/temporal", consolidated=False, chunks=None)
    temp = source["t2m"]
    assert temp.attrs["units"] == "K"
    selected = temp.sel(latitude=slice(37.5, 32), longitude=slice(72.5, 80.5))
    x, y = np.meshgrid(selected.longitude.values, selected.latitude.values)
    assert x.size > 0
    gadm = inside(x, y, shape(args.geometry_dir, "gadm36_IND_1", "Jammu"))
    jk = inside(x, y, shape(args.geometry_dir, "india_states_fixed", "Jammu"))
    ladakh = inside(x, y, shape(args.geometry_dir, "india_states_fixed", "Ladakh"))
    half = np.isclose(x*2, np.round(x*2)) & np.isclose(y*2, np.round(y*2))
    area = np.cos(np.radians(y))
    masks = {
        "GADM combined 0.50 degree area": area * gadm * half,
        "GADM combined 0.50 degree equal point": gadm * half,
        "GADM combined 0.25 degree area": area * gadm,
        "GADM combined 0.25 degree equal point": gadm,
        "fixed UT union 0.50 degree area": area * (jk | ladakh) * half,
        "fixed J&K UT 0.50 degree area": area * jk * half,
    }
    report = {
        "provider": "Earthmover public Icechunk ERA5, AWS Registry of Open Data, CC BY 4.0",
        "bucket": "earthmover-icechunk-era5",
        "prefix": "icechunkV2",
        "snapshot": SNAPSHOT,
        "weather_sha256": WEATHER_SHA,
        "geometry_sha256": FILES,
        "versions": {name: version(name) for name in ("icechunk", "xarray", "zarr", "numpy", "pyshp", "numcodecs", "pcodec")},
        "study_months": {},
    }
    for month in args.months:
        first = datetime.strptime(month, "%Y-%m")
        report["study_months"][month] = compare(
            selected, masks, first, calendar.monthrange(first.year, first.month)[1], observations
        )
        print(f"Completed {month}", file=sys.stderr, flush=True)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
