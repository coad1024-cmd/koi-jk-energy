"""V6: what does the 97.8% pass rate in v3b actually show? Rules and limits are in PREREGISTERED.md.

Energy is ALWAYS synthetic; weather is the published file on the real eligible dates. Growth, season and noise are
calibrated on energy before 2023-12-01, as in v3b. usage: v6_rule_reassessment.py DATA_DIR
"""
import itertools, json, pathlib, sys
import numpy as np, pandas as pd
D = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).resolve().parent; C = "Jammu and Kashmir"
raw = pd.read_csv(D / "daily_energy_met_MU.csv", usecols=["Date", C], parse_dates=["Date"])
g = raw.groupby("Date")[C].agg(["nunique", "first"]); g = g[g["nunique"] == 1]
W = pd.read_csv(D / "Jammu_and_Kashmir.csv", usecols=["date", "2m_temperature_mean"], parse_dates=["date"]).drop_duplicates("date").set_index("date")["2m_temperature_mean"].dropna() - 273.15
idx = g.index.intersection(W.index); n = len(idx); T = W[idx].values
def phase(d): return 2 * np.pi * (np.asarray(d.day_of_year) - 1) / np.where(d.is_leap_year, 366, 365)
def harm(k, p): return np.column_stack([f(j * p) for j in range(1, k + 1) for f in (np.sin, np.cos)])
ph = phase(idx); yr = np.asarray((idx - pd.Timestamp("2013-01-01")).days) / 365.25; one = np.ones((n, 1))
dow = np.eye(7)[np.asarray(idx.day_of_week)][:, 1:]; H1, H3 = harm(1, ph), harm(3, ph); K = np.hstack([one, H3])
win = np.array([y if m == 12 else y - 1 if m <= 2 else -1 for y, m in zip(idx.year, idx.month)]); djf = win > 0
Tcl_in = K @ np.linalg.lstsq(K, T, rcond=None)[0]; Tan = T - Tcl_in                               # used to GENERATE truth, as v3b
old = W["1980":"2012"]; Ko = np.hstack([np.ones((len(old), 1)), harm(3, phase(old.index))])
Tan_pre = T - K @ np.linalg.lstsq(Ko, old.values, rcond=None)[0]                                    # used by the corrected DESIGN
W1d = W.reindex(pd.date_range(W.index.min(), W.index.max())).interpolate(); Tlag = W1d.reindex(idx - pd.Timedelta(days=1)).values
def other_year(k): return W1d.reindex([d - pd.DateOffset(years=k) for d in idx]).values
PLACEBO = {k: other_year(k) for k in (11, 17, 23)}
# calibration on unsealed energy
obs = np.asarray(idx < "2023-12-01"); yo = g.loc[idx, "first"].values
X = np.hstack([one, dow, yr[:, None], H3]); b = np.linalg.lstsq(X[obs], yo[obs], rcond=None)[0]; r = yo[obs] - X[obs] @ b
r = np.clip(r, *np.quantile(r, [.005, .995])); phi = float(np.corrcoef(r[1:], r[:-1])[0, 1]); sd = float(r.std()); slope = float(b[7]); base = b[0] + dow @ b[1:7]
best = min((float(((yo[obs] - Z @ np.linalg.lstsq(Z, yo[obs], rcond=None)[0])**2).sum()), c) for c in np.quantile(Tcl_in, np.linspace(.1, .9, 17))
           for Z in [np.hstack([X[obs][:, :10], np.maximum(c - Tcl_in[obs], 0)[:, None]])])
ch = best[1]; Zc = np.hstack([X[:, :10], np.maximum(ch - Tcl_in, 0)[:, None]]); bc = np.linalg.lstsq(Zc[obs], yo[obs], rcond=None)[0]
L = float(yr.max()); GROW = dict(none=0 * yr, linear=slope * yr, step=slope * L / 1.5 * (yr >= 6), saturating=slope * L * (1 - np.exp(-yr / 3)) / (1 - np.exp(-L / 3)))
SHAPE = dict(harm1=H1 @ b[8:10], harm3=H3 @ b[8:], coldavg=H1 @ bc[8:10] + bc[10] * np.maximum(ch - Tcl_in, 0), coldreal=H1 @ bc[8:10] + bc[10] * np.maximum(ch - T, 0))
def noise(R, seed, s=1.):
    rng = np.random.default_rng(seed); e = np.empty((n, R)); e[0] = rng.normal(0, sd, R); z = rng.normal(0, sd * np.sqrt(1 - phi**2), (n, R))
    for i in range(1, n): e[i] = phi * e[i - 1] + z[i]
    return s * e
def world(E, growth, shape, beta=0., cap=None, supply=0.):
    Y = (base + GROW[growth] + SHAPE[shape] - beta * Tan)[:, None] + E
    if cap:
        for y in np.unique(win[djf]): m = win == y; Y[m] = np.minimum(Y[m], np.quantile(Y[m], cap, axis=0))
    return Y + supply * (Tan * djf)[:, None]

class Design:
    """hinge=True: E1's max(threshold - T, 0), threshold chosen on inner winters. hinge=False: one linear winter term."""
    def __init__(s, base_X, cov, outer, hinge=True, nq=15, window=None):
        s.B, s.cov, s.hinge, s.folds = base_X, cov, hinge, []
        tr_ = lambda y: np.asarray((idx < f"{y}-12-01") & (idx >= (f"{y-window}-12-01" if window else "2000-01-01")))
        for o in outer:
            tr, te = tr_(o), win == o; qs = np.unique(np.quantile(cov[tr], np.linspace(.05, .95, nq))) if hinge else [None]
            inner = [i for i in range(2013 if outer[0] == 2014 else 2014, o)] if hinge else []
            s.folds.append(dict(te=te, base=s.op(base_X, tr, te), aug=[s.op(s.Z(q), tr, te) for q in qs], tail=T[te] < np.quantile(T[tr], .1),
                                inn=[[s.op(s.Z(q), tr_(i), win == i) + (win == i,) for i in inner] for q in qs] if hinge else None))
    def Z(s, q): return np.hstack([s.B, (np.maximum(q - s.cov, 0) if s.hinge else s.cov * djf)[:, None]])
    @staticmethod
    def op(Z, tr, te): return np.linalg.pinv(Z[tr]), tr, Z[te]
    def run(s, Y):
        P = lambda o: o[2] @ (o[0] @ Y[o[1]]); d, m, tail = [], [], []
        for f in s.folds:
            y = Y[f["te"]]; eb = np.abs(y - P(f["base"]))
            pick = np.array([sum(np.abs(Y[i[3]] - P(i)).mean(0) for i in q) for q in f["inn"]]).argmin(0) if s.hinge else np.zeros(Y.shape[1], int)
            ea = np.empty_like(eb)
            for q in np.unique(pick): k = pick == q; o = f["aug"][q]; ea[:, k] = np.abs(y[:, k] - o[2] @ (o[0] @ Y[o[1]][:, k]))
            d.append(ea.mean(0) - eb.mean(0)); m.append(eb.mean(0)); t = f["tail"]
            if t.any(): tail.append(ea[t].mean(0) > eb[t].mean(0))
        return np.array(d), np.array(m), np.array(tail).mean(0) > .5
r12 = lambda d: (d[-1] < 0) & (d.mean(0) < 0)
def tcrit(d): return d.mean(0) / (d.std(0, ddof=1) / np.sqrt(len(d))) < -1.8331                       # one-sided 5%, 9 d.f.
pc = lambda x: round(100 * float(np.mean(x)), 1)

E1X = np.hstack([one, dow, H1]); FIX = np.hstack([one, dow, yr[:, None], H3]); NEW = list(range(2014, 2024))
e1, e1lag = Design(E1X, T, NEW), Design(E1X, Tlag, NEW); plc = {k: Design(E1X, v, NEW) for k, v in PLACEBO.items()}
lagan = Tlag - np.asarray(K @ np.linalg.lstsq(Ko, old.values, rcond=None)[0])
cor = {w: (Design(FIX, Tan_pre, NEW, False, window=w), Design(FIX, lagan, NEW, False, window=w)) for w in (None, 3)}
def score(Y, placebo=True, corrected=True):
    d, m, bad = e1.run(Y); dl, _, _ = e1lag.run(Y); a = r12(d); o = dict(R1=pc(d[-1] < 0), R1_R2=pc(a), R1_R2_R3=pc(a & ~bad), full_rule=pc(a & ~bad & r12(dl)),
        MAE_change_pct=round(100 * float((d.mean(0) / m.mean(0)).mean()), 2), final_winter_change=round(float(d[-1].mean()), 3), prediction_truth=bool(d.mean() < 0 and d[-1].mean() < 0))
    if placebo:
        q = {k: v.run(Y) for k, v in plc.items()}; o["placebo_R1_R2"] = round(float(np.mean([pc(r12(x[0])) for x in q.values()])), 1)
        o["placebo_R1_R2_R3"] = round(float(np.mean([pc(r12(x[0]) & ~x[2]) for x in q.values()])), 1); o["real_beats_all_3_placebos"] = pc(np.all([d.mean(0) < x[0].mean(0) for x in q.values()], 0))
    if corrected:
        for w, (c, cl) in cor.items():
            dc, mc, bc_ = c.run(Y); o[f"corrected_{'all_past' if w is None else 'last_3y'}"] = dict(pass_=pc(r12(dc) & ~bc_ & r12(cl.run(Y)[0]) & tcrit(dc)), without_ttest=pc(r12(dc) & ~bc_), baseline_MAE=round(float(mc.mean()), 2))
    return o
out = dict(days=n, outer_winters=NEW, noise_sd=round(sd, 2), ar1=round(phi, 3), slope=round(slope, 3), cold_hinge_threshold_C=round(float(ch), 1), cold_hinge_coef=round(float(bc[10]), 3),
           tail_winters=int(sum(f["tail"].any() for f in e1.folds)))
# 1. reproduce the original setting (v3b schedule, R1+R2 only)
E = noise(1000, 1); leg = Design(E1X, T, list(range(2015, 2024))); out["original_settings"] = {k: pc(r12(leg.run(world(E, *a))[0])) for k, a in
    dict(N0=("none", "harm1"), N1=("linear", "harm1"), N2=("none", "harm3"), N3=("linear", "harm3")).items()}; print(out, flush=True)
# 2. key worlds
KEY = {"N0 calendar correct": ("none", "harm1"), "N1 growth": ("linear", "harm1"), "N2 winter shape": ("none", "harm3"), "N3 growth + shape (the 97.8% case)": ("linear", "harm3"),
       "S0 growth + season set by AVERAGE cold": ("linear", "coldavg"), "S1 growth + ACTUAL daily cold drives demand": ("linear", "coldreal"),
       "A effect 0.15": ("linear", "harm3", .15), "A effect 0.3": ("linear", "harm3", .3), "A effect 0.6": ("linear", "harm3", .6),
       "C effect 0.3, winter ceiling 60%": ("linear", "harm3", .3, .6), "C effect 0.3, winter ceiling 80%": ("linear", "harm3", .3, .8), "C effect 0.3 cancelled by supply": ("linear", "harm3", .3, None, .3),
       "C no demand effect, cold cuts supply 0.3": ("linear", "harm3", 0., None, .3)}
out["key"] = {}
for k, a in KEY.items(): out["key"][k] = score(world(E, *a)); print(k, out["key"][k], flush=True)
# 3. pre-registered no-effect grid
E = noise(500, 2); out["no_effect_grid"] = {}
for gr, sh, s in itertools.product(("linear", "step", "saturating"), ("harm1", "harm3", "coldavg"), (.5, 1., 1.5)): out["no_effect_grid"][f"{gr}|{sh}|noise x{s}"] = score(world(s * E, gr, sh), placebo=False)
G = list(out["no_effect_grid"].values()); hi = [x for x in G if x["full_rule"] > 10]
rng = lambda f: [min(map(f, G)), max(map(f, G))]
out["grid_summary"] = dict(cases=len(G), full_rule_pct_range=rng(lambda x: x["full_rule"]), cases_over_10pct=len(hi), of_those_expected_error_falls=sum(x["prediction_truth"] for x in hi),
    corrected_all_past_range=rng(lambda x: x["corrected_all_past"]["pass_"]), corrected_last_3y_range=rng(lambda x: x["corrected_last_3y"]["pass_"]))
# 4. corrected design: power by growth form, noise and effect; finer threshold grid for E1
out["power"] = {f"{gr}|noise x{s}|effect {be}": {k: v["pass_"] for k, v in score(world(s * E, gr, "harm3", be), placebo=False).items() if k.startswith("corrected")}
                for gr, s, be in itertools.product(("linear", "step", "saturating"), (.5, 1., 1.5), (.15, .3, .6))}
fine = Design(E1X, T, NEW, nq=40); out["E1_R1_R2_with_40_thresholds"] = {"N3": pc(r12(fine.run(world(E, "linear", "harm3"))[0])), "N0": pc(r12(fine.run(world(E, "none", "harm1"))[0]))}
(HERE / "results/v6.json").write_text(json.dumps(out, indent=1)); print(json.dumps({k: out[k] for k in ("grid_summary", "power", "E1_R1_R2_with_40_thresholds")}, indent=0))
