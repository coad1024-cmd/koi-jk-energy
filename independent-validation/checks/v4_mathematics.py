"""V4: counterexamples and limiting cases. All parameter values are illustrative, none is a Kashmir estimate.
Thermal constants are those used in AGY's own M4 test (45 K, 25 K, R=5, n=m=0.8, 180 min, 10 min).
"""
import json, math, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; rng = np.random.default_rng(7); out = {}
Phi = np.vectorize(lambda z: .5 * math.erfc(-z / math.sqrt(2)))

# F7: SE-5 likelihood, true D ~ N(100, 10), sigma known, MLE of the mean on a grid
D = rng.normal(100, 10, 40000); grid = np.arange(85, 110, .05)
def mle(y, S, keep):
    y, S = y[keep], S[keep]; c = y >= S - 1e-12
    hs, edges = np.histogram(S[c], 400) if c.any() else (np.zeros(1), np.array([0, 1])); mid = (edges[1:] + edges[:-1]) / 2
    ll = [-.5 * ((y[~c] - m) ** 2).sum() / 100 + (hs * np.log(np.clip(1 - Phi((mid - m) / 10), 1e-300, 1))).sum() for m in grid]
    return round(float(grid[int(np.argmax(ll))]), 2)
def fit(a_off, S): return mle(np.minimum(D, S), S, ~a_off)
no = np.zeros(D.size, bool); big = np.full(D.size, 1e6); U = rng.random(D.size)
out["F7_true_mean_100_estimates"] = {
    "partial availability (0<a<=1) depends on demand": fit(no, big),     # y/a recovers D exactly, so no bias
    "outages (a=0) independent of demand": fit(U < .3, big),
    "outages (a=0) likelier at high demand": fit(U < 1 / (1 + np.exp(-(D - 105) / 3)), big),
    "ceiling independent of demand": fit(no, rng.normal(105, 5, D.size)),
    "ceiling lowered when demand is high": fit(no, 105 - .5 * (D - 100) + rng.normal(0, 5, D.size))}

# F9: loss components
A = np.ones((1, 5)); out["F9"] = dict(unknowns=5, equations=int(np.linalg.matrix_rank(A)), free_dimensions=5 - 1)

# F10: staged vs simultaneous peak, P = sum P0 (1 + alpha exp(-s/tau))
t = np.linspace(0, 24, 4801)
def peak(starts, P0, alpha, tau, base=lambda t: 1.0):
    p = sum(np.where(t >= s, p0 * (1 + al * np.exp(-np.clip(t - s, 0, None) / tau)), 0) for s, p0, al in zip(starts, P0, alpha))
    return float((p * base(t)).max())
viol = 0
for _ in range(5000):
    k = rng.integers(2, 8); P0 = rng.uniform(.1, 1, k); al = np.full(k, rng.uniform(0, 3)); tau = rng.uniform(.2, 6)
    viol += peak(np.cumsum(np.r_[0, rng.uniform(0, 3, k - 1)]), P0, al, tau) > peak(np.zeros(k), P0, al, tau) + 1e-9
grow = lambda d: 2 * (1 - np.exp(-d / 6)); st = np.arange(4) * 1.0; P0 = np.ones(4)
out["F10"] = dict(fixed_alpha_trials=5000, staged_peak_higher=int(viol),
    alpha_grows_with_outage=dict(simultaneous=round(peak(np.zeros(4), P0, grow(1 + 0 * st), 6), 2), staged=round(peak(st, P0, grow(1 + st), 6), 2)),
    base_load_rising_15pct_per_h=dict(simultaneous=round(peak(np.zeros(4), P0, np.full(4, .3), .5, lambda t: 1 + .15 * np.minimum(t, 3)), 2),
                                      staged=round(peak(st, P0, np.full(4, .3), .5, lambda t: 1 + .15 * np.minimum(t, 3)), 2)))

# F2 / F17: thermal
oil = lambda K, e=1: e * 45 * ((1 + 5 * K * K) / 6) ** .8; wdg = lambda K: 25 * K ** 1.6
def Kcrit(a, lim): return next(k / 1000 for k in range(300, 4000) if a + oil(k / 1000) + wdg(k / 1000) >= lim)
out["F2_steady_load_pu_reaching_hotspot"] = {f"{a}C": {f"{l}C": round(Kcrit(a, l), 2) for l in (98, 110, 140)} for a in (-10, -5, 0, 20, 40)}
def pickup(a, K0, alpha, tau, outage=4., dt=1 / 60):
    o, w = oil(K0), wdg(K0)
    o *= math.exp(-outage / 3); w *= math.exp(-outage * 6); pk = -99; eq = 0.
    for i in range(int(12 / dt)):
        K = K0 * (1 + alpha * math.exp(-i * dt / tau)); o += (oil(K) - o) * dt / 3; w += (wdg(K) - w) * dt * 6
        h = a + o + w; pk = max(pk, h); eq += math.exp(15000 / 383 - 15000 / (h + 273)) * dt
    return dict(peak_hotspot_C=round(pk), ageing_hours_in_12h=round(eq, 3))
out["F2_pickup_after_4h_outage_ambient_-5C"] = {f"K0={k}, excess={al}, decay={ta}h": pickup(-5, k, al, ta) for k in (.8, 1., 1.2) for al, ta in ((.5, .5), (1., 1.), (1.5, 2.))}
def both(amb, on, h=12, dt=1 / 60):
    r, th, g = oil(1), amb(0) + oil(1), 0.
    for i in range(int(h / dt)):
        a = amb(i * dt); K, e = (1, 1) if on(i * dt) else (0, 0)
        r += (oil(K) - r) * dt / 3; th += (a + oil(K, e) - th) * dt / 3; g = max(g, abs(a + r - th))
    return round(g, 1)
out["F17_max_topoil_gap_K_between_specs"] = {"constant ambient, energized": both(lambda t: 0, lambda t: True),
    "ambient falls 15 K over 6 h": both(lambda t: -2.5 * min(t, 6), lambda t: True), "12 h outage, constant ambient": both(lambda t: 0, lambda t: False)}
out["F8_pure_noise_pass_rate"] = {K: round(.25 + math.asin(1 / math.sqrt(K)) / (2 * math.pi), 3) for K in (3, 9)}
(HERE / "results/v4.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
