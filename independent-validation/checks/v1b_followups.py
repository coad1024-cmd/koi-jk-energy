"""V1b: follow-up checks against primary PDFs, frozen manifests and ERA5 point temperatures.
usage: v1b_followups.py RAW_DIR HUNT_DIR REPO [--fetch-weather]   (without the flag the recorded ERA5 values are reused)
"""
import csv, json, pathlib, re, subprocess, sys
RAW, HUNT, REPO = map(pathlib.Path, sys.argv[1:4]); HERE = pathlib.Path(__file__).resolve().parent; RES = HERE / "results/v1b.json"
old = json.loads(RES.read_text()) if RES.exists() else {}; out = {}
txt = lambda pre: subprocess.run(["pdftotext", "-layout", str(next(RAW.glob(pre + "*.pdf"))), "-"], capture_output=True, text=True).stdout

# F16: are the JPDCL multipliers customer counts?
N = ci = ch = 0; k = 0
for l in txt("8ba0f55460c5").splitlines():
    m = re.search(r"(\d+):(\d\d):(\d\d)\s+(\d+)\s+([\d.,]+)\s+([\d.,]+)\s*$", l)
    if m and int(m[4]):
        saidi, saifi = (float(m[i].replace(",", "")) for i in (5, 6)); N += saifi / int(m[4]); ci += saifi; ch += saidi; k += 1
aud = txt("b486f7e4719f"); assert re.search(r"1107695", aud)
out["jpdcl_multipliers"] = dict(feeders=k, sum=N, audited_consumers_FY2021_22=1107695, ratio=round(N / 1107695, 4),
    implied_monthly_SAIFI=round(ci / N, 2), implied_monthly_SAIDI_h=round(ch / N, 2))

# F2: fleet-average transformer loading in the peak month
a = txt("5348a851a425"); h = txt("84ca46f072ad")
out["dec25_source_lines"] = [re.sub(r"\s+", " ", l).strip() for l in a.splitlines() if re.search(r"1,?180\.66", l)][:3]
out["dt_capacity_line"] = [re.sub(r"\s+", " ", l).strip() for l in h.splitlines() if "5901.61" in l]
assert out["dec25_source_lines"] and out["dt_capacity_line"]
mw = 1180.66e3 / 744; out["fleet_mean_loading_dec25"] = dict(mean_MW=round(mw), capacity_MVA=5901.61, mean_loading_pu=round(mw / 5901.61, 3))

# F11: shared sources
show = lambda c, p: [json.loads(l) for l in subprocess.check_output(["git", "-C", str(REPO), "show", f"{c}:{p}"], text=True).splitlines() if l.strip()]
A = {r["sha256"]: r["slug"] for r in show("b1b3ccf", "data/manifest.jsonl") if r.get("sha256")}
C = {r["sha256"]: r["slug"] for r in show("7410059", "independent/acquisition_manifest.jsonl") if r.get("sha256")}
rows = [r for r in show("adf7c8b", "review/evidence_matrix.jsonl") if r["classification"] == "Independently corroborated"]
out["shared_sources"] = dict(agy=len(A), codex=len(C), identical_files=sorted(A[s] for s in A.keys() & C.keys()),
    corroborated_rows={r["id"]: r["source_locations"] for r in rows})

# F15: weather representativeness, 2022 monthly means
r = [(x["date"][5:7], float(x["2m_temperature_mean"]) - 273.15) for x in csv.DictReader(open(HUNT / "Jammu_and_Kashmir.csv")) if x["date"][:4] == "2022"]
mean = lambda v: round(sum(v) / len(v), 1); wx = {"E1 file": {m: mean([t for a_, t in r if a_ == m]) for m in ("01", "07")}}
if "--fetch-weather" in sys.argv:
    for n, la, lo in (("Srinagar", 34.08, 74.80), ("Jammu", 32.73, 74.86), ("Leh", 34.16, 77.58)):
        u = f"https://archive-api.open-meteo.com/v1/archive?latitude={la}&longitude={lo}&start_date=2022-01-01&end_date=2022-12-31&daily=temperature_2m_mean&timezone=Asia/Kolkata"
        d = json.loads(subprocess.check_output(["curl", "-sSf", "--max-time", "30", "--retry", "2", u]))["daily"]
        wx[n] = {m: mean([v for t, v in zip(d["time"], d["temperature_2m_mean"]) if t[5:7] == m]) for m in ("01", "07")}
else: wx |= {k_: v for k_, v in old["temperature_2022_C"].items() if k_ != "E1 file"}
out["temperature_2022_C"] = wx
RES.write_text(json.dumps(out, indent=1, ensure_ascii=False)); print(json.dumps(out, indent=1, ensure_ascii=False))
