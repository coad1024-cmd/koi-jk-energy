"""V10: checks behind 6_RESPONSE.md. usage: v10_response_checks.py HUNT_DIR REPO   (REPO needs commit fe38237)
a. Does October 2019 reconcile with CEA's revised total, as quoted by Codex (1,237 MU; I could not open CEA's file)?
b. Is AGY's ranking robust to its weights?  c. Do AGY's 7 new tests notice changed facts? (scratch clone only)"""
import json, pathlib, re, subprocess, sys, tempfile
import numpy as np, pandas as pd
out = {}; C = "Jammu and Kashmir"; REPO = pathlib.Path(sys.argv[2]).resolve()
r = pd.read_csv(pathlib.Path(sys.argv[1]) / "daily_energy_met_MU.csv", usecols=["Date", C], parse_dates=["Date"]); g = r.groupby("Date")[C].agg(["nunique", "first"]); g = g[g["nunique"] == 1]["first"]
o, n = g["2019-10"], g["2019-11"]
out["october_2019"] = dict(days=len(o), total=round(o.sum(), 1), missing_day_implied_by_CEA=round(1237 - o.sum(), 1), largest_day=float(o.max()), mean_21_and_23_Oct=round(float(g[["2019-10-21", "2019-10-23"]].mean()), 1), november_days=len(n), november_total=round(n.sum(), 1))
with tempfile.TemporaryDirectory() as t:
    git = lambda *a: subprocess.run(["git", *a], check=True, capture_output=True)
    git("clone", "-q", "--no-checkout", str(REPO), t + "/a"); git("-C", t + "/a", "fetch", "-q", str(REPO), "refs/remotes/origin/m0-capability-assessment-agy"); git("-C", t + "/a", "checkout", "-q", "fe38237")
    d = pathlib.Path(t) / "a"; M, G = (d / "m0_capability_assessment" / f for f in ("01_departmental_capability_matrix.md", "03_ranked_gaps_and_hypotheses.md"))
    R = {m[0]: list(map(int, m[1].split(","))) for m in re.findall(r"`((?:VGAP|HYP)-\d+)` \|.*?\*\*\d\.\d\d\*\* \(`([\d, ]+)`\)", G.read_text())}
    W = np.random.default_rng(20261231).dirichlet([1] * 4, 20000)
    for pre in ("VGAP", "HYP"):
        k = [x for x in R if x.startswith(pre)]; top = (W @ np.array([R[x] for x in k]).T).argmax(1); out[f"{pre}_share_ranked_first_random_weights"] = {x: round(float((top == i).mean()), 2) for i, x in enumerate(k) if (top == i).any()}
    test = lambda: subprocess.run([sys.executable, "-B", "-m", "unittest", "tests.test_m0_capability_assessment"], cwd=d, capture_output=True).returncode == 0
    out["agy_tests_pass_unchanged"] = test(); out["agy_tests_still_pass_after"] = {}
    for f, a, b in ((M, "16,383", "61,383"), (M, "very few DT meters are functional", "most DT meters are functional"), (M, "`8` visited substations functioning", "`80` visited substations functioning"), (M, "(`p.27`)", "(`p.72`)"), (G, "77.90%", "97.70%")):
        s = f.read_text(); assert a in s, a; f.write_text(s.replace(a, b)); out["agy_tests_still_pass_after"][f"{a} -> {b}"] = test(); f.write_text(s)
(pathlib.Path(__file__).resolve().parent / "results/v10.json").write_text(json.dumps(out, indent=1, ensure_ascii=False)); print(json.dumps(out, indent=1, ensure_ascii=False))
