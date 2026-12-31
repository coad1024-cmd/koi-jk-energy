"""V5: independent checks of AGY/Codex E1 gates G-E1-02..06. Does not import Codex's audit. No weather-energy fit.

Part A rebuilds dates, conflicts and winter folds. Part B looks for a level break near Oct 2019 in energy alone
(values from 2023-12-01 are masked). Part C asks which day window and spatial mask reproduce the published
temperature, using hourly ERA5 (via Open-Meteo, no elevation downscaling), averaged without population
weights over 0.5-degree points inside boundary files taken from the authors' own repository.
usage: v5_gate_checks.py HUNT_DIR [--fetch]    (without --fetch, recorded Part C results are kept)
"""
import json, pathlib, struct, subprocess, sys, time
import numpy as np, pandas as pd
D = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).resolve().parent; RES = HERE / "results/v5.json"
old = json.loads(RES.read_text()) if RES.exists() else {}; out = {}; C = "Jammu and Kashmir"; SEAL = pd.Timestamp("2023-12-01")
raw = pd.read_csv(D / "daily_energy_met_MU.csv", usecols=["Date", C], parse_dates=["Date"])
w = pd.read_csv(D / "Jammu_and_Kashmir.csv", usecols=["date", "2m_temperature_mean"], parse_dates=["date"]).set_index("date")["2m_temperature_mean"]

# A. dates and folds
g = raw.groupby("Date")[C].agg(["nunique", "size", "first"]); conf = g.index[g["nunique"] > 1]
ok = g.index[g["nunique"] == 1]; days = ok.intersection(w.dropna().index)
out["dates"] = dict(rows=len(raw), labels=len(g), repeated=int((g["size"] > 1).sum()), conflicting=[str(d.date()) for d in conf],
    usable=len(ok), paired=len(days), lost=[str(d.date()) for d in ok.difference(days)], weather_blank=[str(d.date()) for d in w.index[w.isna()]], weather_last=str(w.index.max().date()))
doy = (np.asarray(days.day_of_year) - 1) / np.where(days.is_leap_year, 366, 365)
X = np.column_stack([np.ones(len(days)), np.eye(7)[np.asarray(days.day_of_week)][:, :6], np.sin(2 * np.pi * doy), np.cos(2 * np.pi * doy)])
T = w[days].values; F = []
for y in range(2012, 2025):
    a, b = pd.Timestamp(f"{y}-12-01"), pd.Timestamp(f"{y+1}-03-01")
    full = a >= g.index.min() and b - pd.Timedelta(days=1) <= g.index.max(); te = np.asarray((days >= a) & (days < b)); tr = np.asarray(days < a)
    r = int(np.linalg.matrix_rank(X[tr])) if tr.any() else 0
    hinge = bool(tr.any() and np.linalg.matrix_rank(np.column_stack([X[tr], np.maximum(np.median(T[tr]) - T[tr], 0)])) == 10)
    if te.any(): F.append(dict(winter=y, calendar_complete=bool(full), paired=int(te.sum()), months=int(len(set(days[te].month))), train=int(tr.sum()), calendar_rank=r, median_hinge_full_rank=hinge))
out["folds"] = F

# B. level break near the 31 Oct 2019 reorganisation
s = g.loc[ok, "first"]; s = s[s.index < SEAL]; R = {}
for y in range(2014, 2023):
    c = pd.Timestamp(f"{y}-10-31"); pre, post = s[c - pd.Timedelta(days=60):c - pd.Timedelta(days=1)], s[c:c + pd.Timedelta(days=59)]
    R[y] = round(float(post.median() / pre.median() - 1) * 100, 1)
out["median_change_pct_60d_after_vs_before_31_Oct"] = R
out["energy_1_to_15_Nov_2019"] = {str(k.date()): v for k, v in s["2019-11-01":"2019-11-15"].items()}

# C. which window and mask reproduce the published temperature?
def curl(u): return subprocess.check_output(["curl", "-sSfL", "--max-time", "60", "--retry", "4", "--retry-delay", "10", "--retry-all-errors", u])
def polygons(name):
    B = "https://raw.githubusercontent.com/kieranmrhunt/india-renewable/888794c99937af0b338ebb5021207c4e326257fd/notebooks/other-files/" + name
    dbf, shp = curl(B + ".dbf"), curl(B + ".shp"); n, hl, rl = struct.unpack("<IHH", dbf[4:12]); p = 100; o = {}
    for i in range(n):
        L = 2 * struct.unpack(">I", shp[p + 4:p + 8])[0]; r = shp[p + 8:p + 8 + L]; p += 8 + L
        if struct.unpack("<I", r[:4])[0] != 5: continue
        k, m = struct.unpack("<2I", r[36:44]); parts = list(struct.unpack(f"<{k}I", r[44:44 + 4 * k])) + [m]
        xy = np.frombuffer(r[44 + 4 * k:44 + 4 * k + 16 * m], "<f8").reshape(-1, 2)
        o[" ".join(dbf[hl + i * rl:hl + (i + 1) * rl].decode("latin1").split())] = [xy[s:e] for s, e in zip(parts, parts[1:])]
    return o
def inside(x, y, rings):
    c = False
    for r in rings:
        x1, y1 = r[:-1].T; x2, y2 = r[1:].T; m = (y1 > y) != (y2 > y)
        c ^= bool((x < (x2[m] - x1[m]) * (y - y1[m]) / (y2[m] - y1[m]) + x1[m]).sum() % 2)
    return c
if "--fetch" in sys.argv:
    fx, gd = polygons("india_states_fixed"), polygons("gadm36_IND_1"); pick = lambda o, s: next(v for k, v in o.items() if s in k)
    P = np.array([(la, lo) for la in np.arange(32, 37.6, .5) for lo in np.arange(72.5, 80.6, .5)])
    I = lambda r: np.array([inside(lo, la, r) for la, lo in P])
    M = {"J&K UT only (india_states_fixed)": I(pick(fx, "Jammu")), "Ladakh only (india_states_fixed)": I(pick(fx, "Ladakh")), "GADM 3.6 J&K state (includes Ladakh)": I(pick(gd, "Jammu"))}
    M["J&K UT + Ladakh (india_states_fixed)"] = M["J&K UT only (india_states_fixed)"] | M["Ladakh only (india_states_fixed)"]
    res = {}
    for first in ("2014-01-01", "2020-01-01", "2022-01-01", "2022-07-01"):
        d0 = pd.Timestamp(first); a, b = d0 - pd.Timedelta(days=2), d0 + pd.Timedelta(days=32)
        use = np.flatnonzero(np.any(list(M.values()), axis=0) if first[:4] == "2022" else M["GADM 3.6 J&K state (includes Ladakh)"]); H = np.full((len(P), 35 * 24), np.nan)
        for i in range(0, len(use), 30):
            q = P[use[i:i + 30]]; u = ("https://archive-api.open-meteo.com/v1/archive?latitude=" + ",".join(str(x[0]) for x in q) + "&longitude=" + ",".join(str(x[1]) for x in q)
                 + f"&start_date={a.date()}&end_date={b.date()}&hourly=temperature_2m&models=era5&elevation=" + ",".join(["nan"] * len(q)) + "&timezone=UTC")
            H[use[i:i + 30]] = [x["hourly"]["temperature_2m"] for x in json.loads(curl(u))]; time.sleep(2)
        t = w[pd.date_range(first, periods=31)].values - 273.15; lab = [48 + 24 * i for i in range(31)]
        for mn, m in M.items():
            if np.isnan(H[m]).any(): continue
            c = np.cos(np.radians(P[m, 0])); h = (H[m] * c[:, None]).sum(0) / c.sum(); day = lambda o: np.array([h[l + o:l + o + 24].mean() for l in lab])
            sd = {o: float((t - day(o)).std()) for o in range(-30, 31)}
            res[f"{first[:7]} | {mn}"] = dict(points=int(m.sum()), published_mean_C=round(float(t.mean()), 2), unweighted_ERA5_mean_C=round(float(day(0).mean()), 2),
                residual_sd_K=dict(UTC_day=round(sd[0], 3), IST_day=round((sd[-5] + sd[-6]) / 2, 3)), best_offset_hours_from_UTC_day=min(sd, key=sd.get))
    out["weather_window_and_mask"] = res
else: out["weather_window_and_mask"] = old["weather_window_and_mask"]
RES.write_text(json.dumps(out, indent=1)); print(json.dumps(out["weather_window_and_mask"], indent=1))
