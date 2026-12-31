"""V7: do day-to-day changes in E1's weather file track populated places? Weather only; no energy is read.
usage: v7_weather_proxy.py DATA_DIR [--fetch]   (daily ERA5 means on UTC days via Open-Meteo, no elevation adjustment)"""
import json, pathlib, subprocess, sys
import numpy as np, pandas as pd
D = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).resolve().parent; F = HERE / "results/v7_towns.csv"
TOWN = dict(Srinagar=(34.08, 74.80), Baramulla=(34.20, 74.35), Anantnag=(33.73, 75.15), Jammu=(32.73, 74.87), Kathua=(32.37, 75.52), Udhampur=(32.92, 75.14), Leh=(34.15, 77.58))
if "--fetch" in sys.argv:
    q = lambda i: ",".join(str(v[i]) for v in TOWN.values())
    u = f"https://archive-api.open-meteo.com/v1/archive?latitude={q(0)}&longitude={q(1)}&start_date=2013-12-01&end_date=2024-02-29&daily=temperature_2m_mean&models=era5&elevation=" + ",".join(["nan"] * len(TOWN)) + "&timezone=UTC"
    J = json.loads(subprocess.check_output(["curl", "-sSfL", "--max-time", "90", "--retry", "4", "--retry-delay", "10", "--retry-all-errors", u]))
    pd.DataFrame({k: x["daily"]["temperature_2m_mean"] for k, x in zip(TOWN, J)}, index=pd.Index(J[0]["daily"]["time"], name="date")).round(2).to_csv(F)
t = pd.read_csv(F, index_col="date", parse_dates=True)
w = pd.read_csv(D / "Jammu_and_Kashmir.csv", usecols=["date", "2m_temperature_mean"], parse_dates=["date"]).set_index("date")["2m_temperature_mean"].reindex(t.index) - 273.15
a = t.assign(E1_file=w).dropna(); p = 2 * np.pi * a.index.day_of_year / 365.25
K = np.column_stack([np.ones(len(a))] + [f(j * p) for j in (1, 2, 3) for f in (np.sin, np.cos)])
an = a - K @ np.linalg.lstsq(K, a.values, rcond=None)[0]; m = a.index.month.isin([12, 1, 2]); wy = a.index.year - (a.index.month <= 2)
an, lev, wy = an[m], a[m], wy[m]; within = an - an.groupby(wy).transform("mean")
KV, JM = ["Srinagar", "Baramulla", "Anantnag"], ["Jammu", "Kathua", "Udhampur"]; c = lambda f, x: round(float(f["E1_file"].corr(x)), 3)
out = dict(winters=int(len(set(wy))), days=int(m.sum()), winter_mean_C={k: round(float(v), 1) for k, v in lev.mean().items()}, anomaly_sd_K={k: round(float(v), 2) for k, v in an.std().items()},
    anomaly_correlation={k: c(an, an[k]) for k in TOWN}, within_winter_only={k: c(within, within[k]) for k in TOWN},
    composite_by_Kashmir_weight={f"{s:.2f}": c(an, s * an[KV].mean(axis=1) + (1 - s) * an[JM].mean(axis=1)) for s in (0, .25, .5, .75, 1)})
half = .5 * an[KV].mean(axis=1) + .5 * an[JM].mean(axis=1); by = [c(an[wy == y], half[wy == y]) for y in sorted(set(wy))]; out["composite_0.5_by_winter"] = dict(min=min(by), median=float(np.median(by)), max=max(by))
(HERE / "results/v7.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
