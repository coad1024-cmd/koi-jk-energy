"""V3a: audit of the raw E1 inputs (Zenodo 14983362 v1.0). No weather-energy fit is performed.

Energy values from 2023-12-01 onward are masked on load, so the final winter stays sealed;
only their presence and duplicate status are reported.
usage: v3a_e1_data_audit.py DATA_DIR
"""
import hashlib, json, pathlib, sys
import numpy as np, pandas as pd

D = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).resolve().parent
SHA = {"daily_energy_met_MU.csv": "c1ed43233427ed440880c26dfdf3e3ae34c9cabb9f9d6b9cd7b70c1d60fd7adc",
       "corrected_daily_energy_met_MU.csv": "b74c61845a35968a6bceaa9456ee682c71719081552dac6893609980a8e9fe46",
       "Jammu_and_Kashmir.csv": "c222ca1a277b2b9808a3611463431454674ac4c2aa13be6da676e7e4e57a5fb8"}
for f, h in SHA.items():
    assert hashlib.sha256((D / f).read_bytes()).hexdigest() == h, f
SEAL = pd.Timestamp("2023-12-01"); C = "Jammu and Kashmir"

def load(f):
    x = pd.read_csv(D / f, usecols=["Date", C], parse_dates=["Date"])
    present = x[C].notna(); x.loc[x.Date >= SEAL, C] = np.nan
    return x.assign(present=present)

raw, cor = load("daily_energy_met_MU.csv"), load("corrected_daily_energy_met_MU.csv")
out = {}
for n, x in (("raw", raw), ("corrected", cor)):
    d = x.Date.value_counts(); span = pd.date_range(x.Date.min(), x.Date.max())
    dup = x[x.Date.isin(d[d > 1].index) & (x.Date < SEAL)].groupby("Date")[C].nunique()
    out[n] = dict(rows=len(x), distinct=len(d), missing=len(span.difference(d.index)), dup_dates=int((d > 1).sum()),
                  conflicting_dup_unsealed=int((dup > 1).sum()), blank_values=int((~x.present).sum()),
                  file_order_monotonic=bool(x.Date.is_monotonic_increasing))
both = (raw[C] - cor[C]).where(raw[C].notna() & cor[C].notna())
out["raw_vs_corrected"] = dict(rows_differing=int((both.abs() > 1e-9).sum()),
    raw_present_corrected_blank=int((raw.present & ~cor.present).sum()), max_abs_diff=float(both.abs().max()))
u = raw[raw.Date < SEAL].groupby("Date")[C].agg(["nunique", "first"])
s = u[u["nunique"] == 1]["first"]
med = s.rolling(31, center=True, min_periods=10).median()
out["raw_outliers_gt_40pct_from_31d_median"] = {str(k.date()): v for k, v in s[(s / med - 1).abs() > .4].items()}
pres = raw[raw.present].drop_duplicates("Date").set_index("Date").index
W = []
for y in range(2013, 2024):
    days = pd.date_range(f"{y}-12-01", pd.Timestamp(f"{y+1}-03-01") - pd.Timedelta(days=1))
    v = s.reindex(days)
    W.append(dict(winter=f"{y}-{(y+1)%100:02d}", days=len(days), present=int(days.isin(pres).sum()),
                  mean_GWh=None if y == 2023 else round(float(v.mean()), 2), sd=None if y == 2023 else round(float(v.std()), 2)))
out["winters"] = W
s2 = s[s.index.year >= 2013]
out["annual_mean_GWh"] = {int(k): round(float(v), 2) for k, v in s2.groupby(s2.index.year).mean().items()}
out["monthly_mean_GWh_2013_2023"] = {int(k): round(float(v), 2) for k, v in s2.groupby(s2.index.month).mean().items()}
w = pd.read_csv(D / "Jammu_and_Kashmir.csv", parse_dates=["date"]).drop_duplicates("date").set_index("date")
t = w["2m_temperature_mean"].loc["2013":] - 273.15
out["weather"] = dict(first=str(w.index.min().date()), last=str(w.index.max().date()), rows=len(w),
    missing_in_energy_span=int(len(pd.date_range("2013-01-01", "2024-04-28").difference(w.index))),
    t2m_blank=int(w["2m_temperature_mean"].isna().sum()),
    monthly_mean_C={int(k): round(float(v), 1) for k, v in t.groupby(t.index.month).mean().items()},
    utci_blank=int(w.utci_mean.isna().sum()))
(HERE / "results/v3a.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
