"""V8: how much data is enough? All rates below are ASSUMED ranges, shown so they can be replaced. Not local estimates."""
import json, pathlib
import numpy as np
z = 1.959964; zb = .841621; up = lambda x: int(np.ceil(x)); out = {}
# a. share of failures due to one cause, 95% interval of +/-10 or 15 points, worst case p=0.5; design effect = clustering by workshop/batch
out["inspections_for_cause_share"] = {f"+/-{int(h*100)} points, design effect {de}": up(de * z**2 * .25 / h**2) for h in (.1, .15) for de in (1, 1.5, 2)}
# b. failed vs comparable surviving units: detect an odds ratio for "loaded above nameplate", 80% power, 5% two-sided (unmatched approximation)
def cc(p0, OR, m):
    p1 = OR * p0 / (1 + p0 * (OR - 1)); pb = (p1 + m * p0) / (1 + m); return up((z * np.sqrt((1 + 1 / m) * pb * (1 - pb)) + zb * np.sqrt(p1 * (1 - p1) + p0 * (1 - p0) / m))**2 / (p1 - p0)**2)
out["failed_units_needed_with_2_survivors_each"] = {f"overloaded among survivors {p}, odds ratio {o}": cc(p, o, 2) for p in (.1, .2, .3) for o in (2, 3, 5)}
# c. is the winter failure rate higher? total events when winter is a 5/12 share of exposure
def ev(rr, s=5 / 12): p = rr * s / (rr * s + 1 - s); return up((z * np.sqrt(s * (1 - s)) + zb * np.sqrt(p * (1 - p)))**2 / (p - s)**2)
out["failure_events_to_detect_winter_rate_ratio"] = {str(r): ev(r) for r in (1.25, 1.5, 2)}
# d. median outage duration within +/-20%, lognormal durations with log-sd s
out["interruptions_for_median_duration_within_20pct"] = {f"log-sd {s}": up((z * np.sqrt(np.pi / 2) * s / np.log(1.2))**2) for s in (.8, 1.2, 1.6)}
# e. share of a decaying restoration spike kept by interval averaging: tau/D * (1 - exp(-D/tau))
out["share_of_restoration_spike_visible"] = {f"{D}-min average, decay {int(t*60)} min": round(float(t / (D / 60) * (1 - np.exp(-(D / 60) / t))), 2) for D in (15, 30, 60) for t in (.25, .5, 1, 2)}
# f. second-inspector agreement: half-width of 95% interval if true agreement is 80%
out["agreement_half_width_points_at_80pct"] = {str(n): round(100 * z * np.sqrt(.16 / n), 1) for n in (30, 50, 100)}
# g. does the public record show a winter excess? Figures from AGY's evidence store: FY2020-21 rate 27.14%, 48,716 units (Mar 2026), press count 1,043 (Nov 2024).
#    Three different years and definitions, so this only shows that one monthly count cannot establish an excess.
out["average_month_if_rate_were_27.14pct_of_48716"] = round(.2714 * 48716 / 12); out["press_count_Nov_2024"] = 1043
out["yearly_failures_in_one_division_at_that_rate"] = {"Shopian, 2398 units": round(.2714 * 2398), "Kupwara, 2713 units": round(.2714 * 2713)}
p = pathlib.Path(__file__).resolve().parent / "results/v8.json"; p.write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=0))
