"""V3b: operating characteristics of E1's success rule on SYNTHETIC energy with known truth.

The covariate is the real published temperature on the real eligible dates. The energy target is always
simulated, so no real weather-energy relationship is estimated. Growth, seasonal shape and AR(1) noise are
set from unsealed (< 2023-12-01) energy without using weather.
Simplification: threshold candidates are 15 training-temperature quantiles, not every observed value.
usage: v3b_e1_rule_simulation.py DATA_DIR
"""
import json, pathlib, sys
import numpy as np, pandas as pd

D = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).resolve().parent
R = 1000; rng = np.random.default_rng(20261231); C = "Jammu and Kashmir"
raw = pd.read_csv(D / "daily_energy_met_MU.csv", usecols=["Date", C], parse_dates=["Date"])
g = raw.groupby("Date")[C].agg(["nunique", "first"]); g = g[g["nunique"] == 1]          # drop conflicting dates
w = pd.read_csv(D / "Jammu_and_Kashmir.csv", usecols=["date", "2m_temperature_mean"], parse_dates=["date"]).drop_duplicates("date").set_index("date")["2m_temperature_mean"] - 273.15
idx = g.index.intersection(w.dropna().index); T = w[idx].values; n = len(idx)
yr = np.asarray((idx - pd.Timestamp("2013-01-01")).days) / 365.25
ph = 2 * np.pi * (np.asarray(idx.day_of_year) - 1) / np.where(idx.is_leap_year, 366, 365)
dow = np.eye(7)[np.asarray(idx.day_of_week)][:, 1:]
harm = lambda k: np.column_stack([f(j * ph) for j in range(1, k + 1) for f in (np.sin, np.cos)])
one = np.ones((n, 1))
clim = harm(3); clim = np.hstack([one, clim]); Tan = T - clim @ np.linalg.lstsq(clim, T, rcond=None)[0]   # weather anomaly
obs = np.asarray(idx < "2023-12-01"); yo = g.loc[idx, "first"].values
X = np.hstack([one, dow, yr[:, None], harm(3)]); b = np.linalg.lstsq(X[obs], yo[obs], rcond=None)[0]
res = yo[obs] - X[obs] @ b; res = np.clip(res, *np.quantile(res, [.005, .995]))
phi = float(np.corrcoef(res[1:], res[:-1])[0, 1]); sd = float(res.std()); slope = float(b[7])
one_h, all_h = X[:, 8:10] @ b[8:10], X[:, 8:] @ b[8:]; base = float(b[0]) + dow @ b[1:7]

def noise():
    e = np.empty((n, R)); e[0] = rng.normal(0, sd, R); z = rng.normal(0, sd * np.sqrt(1 - phi**2), (n, R))
    for i in range(1, n): e[i] = phi * e[i - 1] + z[i]
    return e
win = np.array([y if m == 12 else y - 1 if m <= 2 else -1 for y, m in zip(idx.year, idx.month)])
OUT = list(range(2015, 2024))                          # two development winters before the first outer fold

def run(Y, base_X, cov):
    """Return paired winter MAE (augmented - baseline) and baseline MAE, each folds x R."""
    diff, bm, bias = [], [], []
    for o in OUT:
        start = np.datetime64(f"{o}-12-01"); tr = np.asarray(idx < start); te = win == o
        qs = np.unique(np.quantile(cov[tr], np.linspace(.05, .95, 15)))
        inner = [i for i in range(2014, o) if (win == i).sum() > 30]
        sc = np.zeros((len(qs), R))
        for i in inner:
            t2 = np.asarray(idx < np.datetime64(f"{i}-12-01")); v = win == i
            for q, c in enumerate(qs):
                Z = np.hstack([base_X, np.maximum(c - cov, 0)[:, None]])
                sc[q] += np.abs(Y[v] - Z[v] @ (np.linalg.pinv(Z[t2]) @ Y[t2])).mean(0)
        pick = sc.argmin(0); aug = np.empty(R)
        for q in np.unique(pick):
            Z = np.hstack([base_X, np.maximum(qs[q] - cov, 0)[:, None]]); r = pick == q
            aug[r] = np.abs(Y[te][:, r] - Z[te] @ (np.linalg.pinv(Z[tr]) @ Y[tr][:, r])).mean(0)
        e = Y[te] - base_X[te] @ (np.linalg.pinv(base_X[tr]) @ Y[tr])
        m = np.abs(e).mean(0); diff.append(aug - m); bm.append(m); bias.append(e.mean(0))
    return np.array(diff), np.array(bm), np.array(bias)

E1 = np.hstack([one, dow, harm(1)]); FIX = np.hstack([one, dow, yr[:, None], harm(3)])
grow = slope * yr
def rationed(Y):                                       # yearly ceiling at that winter-year's 60th pct of DJF demand
    Y = Y.copy()
    for y in range(2012, 2024):
        m = win == y
        if m.sum(): Y[m] = np.minimum(Y[m], np.quantile(Y[m], .6, axis=0))
    return Y
def scen(growth, shape, beta, ration=False, supply=0.):
    Y = (base + (grow if growth else 0) + (all_h if shape else one_h) - beta * Tan)[:, None] + noise()
    if ration: Y = rationed(Y)
    if supply: Y = Y + supply * (Tan * (win > 0))[:, None]  # colder -> less supply available in winter
    return Y
S = {"N0 no effect, baseline correct": (0, 0, 0), "N1 no effect + growth": (1, 0, 0), "N2 no effect + winter shape": (0, 1, 0),
     "N3 no effect + growth + shape": (1, 1, 0), "A1 effect 0.3 GWh/K": (1, 1, .3), "A2 effect 0.3 + winter ceiling": (1, 1, .3, True),
     "A3 effect 0.3 + cold cuts supply 0.3": (1, 1, .3, False, .3)}
out = dict(R=R, days=n, outer_winters=len(OUT), slope_GWh_per_yr=round(slope, 3), noise_sd=round(sd, 2), ar1=round(phi, 3),
           winter_anomaly_sd_K=round(float(Tan[win > 0].std()), 2), results={})
for k, a in S.items():
    Y = scen(*a); r = {}
    for nm, B, cov in (("E1_as_written", E1, T), ("revised_trend_3harm_anomaly", FIX, Tan)):
        d, m, bi = run(Y, B, cov); mean = d.mean(0); rel = mean / m.mean(0)
        r[nm] = dict(pass_E1_rule=round(float(((d[-1] < 0) & (mean < 0)).mean()), 3),
                     pass_strict=round(float(((d[-1] < 0) & (rel < -.02) & ((d < 0).sum(0) >= 7)).mean()), 3),
                     mean_MAE_change_pct=round(100 * float(rel.mean()), 2), baseline_MAE=round(float(m.mean()), 2), baseline_bias=round(float(bi.mean()), 2))
    out["results"][k] = r; print(k, r, flush=True)
(HERE / "results/v3b.json").write_text(json.dumps(out, indent=1)); print({k: v for k, v in out.items() if k != "results"})
