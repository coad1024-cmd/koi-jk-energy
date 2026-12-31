"""V9: check Codex's claim that E1's weather is an EQUAL-point mean on ERA5's own 0.25-degree grid (UTC days).
Different provider (Open-Meteo, values rounded to 0.1 C) and own code. Mar 2016 and Dec 2021 were not tested by Codex or in v5.
usage: v9_weather_native_grid.py DATA_DIR [--fetch]"""
import json, pathlib, struct, subprocess, sys, time
import numpy as np, pandas as pd
D = pathlib.Path(sys.argv[1]); RES = pathlib.Path(__file__).resolve().parent / "results/v9.json"
if "--fetch" not in sys.argv: print("recorded values kept"); raise SystemExit
def curl(u): return subprocess.check_output(["curl", "-sSfL", "--max-time", "60", "--retry", "5", "--retry-delay", "15", "--retry-all-errors", u])
def get(u):
    for _ in range(6):                                     # the service sometimes truncates its reply
        try: return json.loads(curl(u))
        except (json.JSONDecodeError, subprocess.CalledProcessError): time.sleep(15)
    raise SystemExit("weather service unavailable")
B = "https://raw.githubusercontent.com/kieranmrhunt/india-renewable/888794c99937af0b338ebb5021207c4e326257fd/notebooks/other-files/gadm36_IND_1"
dbf, shp = curl(B + ".dbf"), curl(B + ".shp"); n, hl, rl = struct.unpack("<IHH", dbf[4:12]); p = 100
for i in range(n):
    L = 2 * struct.unpack(">I", shp[p + 4:p + 8])[0]; r = shp[p + 8:p + 8 + L]; p += 8 + L
    if b"Jammu" in dbf[hl + i * rl:hl + (i + 1) * rl]: break
k, m = struct.unpack("<2I", r[36:44]); parts = list(struct.unpack(f"<{k}I", r[44:44 + 4 * k])) + [m]; xy = np.frombuffer(r[44 + 4 * k:44 + 4 * k + 16 * m], "<f8").reshape(-1, 2)
def inside(x, y):
    c = False
    for a, b in zip(parts, parts[1:]):
        x1, y1 = xy[a:b][:-1].T; x2, y2 = xy[a:b][1:].T; q = (y1 > y) != (y2 > y); c ^= bool((x < (x2[q] - x1[q]) * (y - y1[q]) / (y2[q] - y1[q]) + x1[q]).sum() % 2)
    return c
P = np.array([(la, lo) for la in np.arange(32, 37.6, .25) for lo in np.arange(72.5, 80.6, .25) if inside(lo, la)])
w = pd.read_csv(D / "Jammu_and_Kashmir.csv", usecols=["date", "2m_temperature_mean"], parse_dates=["date"]).set_index("date")["2m_temperature_mean"] - 273.15; out = {"points": len(P)}
for a in ("2016-03-01", "2019-11-01", "2021-12-01"):
    d = pd.date_range(a, periods=pd.Timestamp(a).days_in_month); T = []
    for i in range(0, len(P), 12):
        q = P[i:i + 12]; j = get(("https://archive-api.open-meteo.com/v1/archive?latitude=" + ",".join(map(str, q[:, 0])) + "&longitude=" + ",".join(map(str, q[:, 1])) + f"&start_date={d[0].date()}&end_date={d[-1].date()}&hourly=temperature_2m&models=era5&elevation=" + ",".join(["nan"] * len(q)) + "&timezone=UTC"))
        T += [np.reshape(x["hourly"]["temperature_2m"], (-1, 24)).mean(1) for x in j]; time.sleep(1)
    T = np.array(T, float); t = w[d].values; c = np.cos(np.radians(P[:, 0])); rm = lambda v: round(float(np.sqrt(((v - t)**2).mean())), 4)
    out[a[:7]] = dict(equal_point_RMSE_K=rm(T.mean(0)), area_weighted_RMSE_K=rm((T * c[:, None]).sum(0) / c.sum())); print(a, out[a[:7]], flush=True)
RES.write_text(json.dumps(out, indent=1)); print(out)
