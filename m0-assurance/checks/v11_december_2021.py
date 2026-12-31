"""V11: v9 failed to match in December 2021. Is Codex's description wrong, or v9's Open-Meteo download?
Uses the pinned ERA5 mirror and mask code from Codex's weather_followup.py (b6ce540), so it is a repeat on a new month, not an independent source.
usage: v11_december_2021.py WEATHER_FOLLOWUP_PY WEATHER_CSV GEOMETRY_DIR   (run with the uv packages listed in Codex's WEATHER_FOLLOWUP.md)"""
import csv, importlib.util, json, pathlib, sys
import icechunk, numpy as np, xarray as xr
sp = importlib.util.spec_from_file_location("w", sys.argv[1]); w = importlib.util.module_from_spec(sp); sp.loader.exec_module(w)
obs = {r["date"]: float(r["2m_temperature_mean"]) - 273.15 for r in csv.DictReader(open(sys.argv[2])) if r["2m_temperature_mean"]}
st = icechunk.s3_storage(bucket="earthmover-icechunk-era5", prefix="icechunkV2", region="us-east-1", anonymous=True)
t = xr.open_zarr(icechunk.Repository.open(st).readonly_session(snapshot_id=w.SNAPSHOT).store, group="single/temporal", consolidated=False, chunks=None)["t2m"]
t = t.sel(latitude=slice(37.5, 32), longitude=slice(72.5, 80.5), valid_time=slice("2021-12-01T00", "2021-12-31T23")).transpose("valid_time", "latitude", "longitude")
x, y = np.meshgrid(t.longitude.values, t.latitude.values); m = w.inside(x, y, w.shape(pathlib.Path(sys.argv[3]), "gadm36_IND_1", "Jammu"))
d = t.values[:, m].mean(1).reshape(-1, 24).mean(1) - 273.15; p = np.array([obs[f"2021-12-{i:02d}"] for i in range(1, 32)])
out = dict(month="2021-12", points=int(m.sum()), equal_point_RMSE_K=round(float(np.sqrt(((d - p)**2).mean())), 5), largest_daily_difference_K=round(float(np.abs(d - p).max()), 5))
(pathlib.Path(__file__).resolve().parent / "results/v11.json").write_text(json.dumps(out, indent=1)); print(out)
