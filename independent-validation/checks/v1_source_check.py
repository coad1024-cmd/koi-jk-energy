"""V1: re-read load-bearing numbers in the primary PDFs with poppler (neither agent's stored text is used).
Prints the source lines so that cell meaning, not just presence, can be judged.
usage: v1_source_check.py RAW_DIR
"""
import hashlib, json, pathlib, re, subprocess, sys
RAW = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).resolve().parent
Q = [("KPDCL audit FY25-26", "5348a851a425", ["10,?783.80", "10,?661.88", "43.97 ?%", "2880.65", "2684.24", "1330.05", "1573.26", "16,?383", "very few DT meters"]),
     ("KPDCL audit FY24-25", "fe368cc566b3", ["33.65 ?%", "107.83 ?%", "94.57"]),
     ("Rajya Sabha Q.4148", "bf2fc6ea913f", ["38.47", "49.81"]),
     ("CEA DT benchmark preprint", "7fe27a7def75", ["27.14", "Central Electricity|CEA"]),
     ("CAG 2011", "f02eea0539f5", ["15,?394", "9,?310", "34,?586"]),
     ("JERC 2023 SoP", "f21c674b63ea", ["96 hours", "within 24 hours for urban"]),
     ("Winter Handbook", "84ca46f072ad", ["49,?935", "49,?008", "1,?096", r"\b824\b"]),
     ("JPDCL reliability Oct 2026", "8ba0f55460c5", ["LAKHRI", "SAIFI", "[Cc]onsumer"])]
out = {}
def scan(name, path, pats):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == path.stem, name
    pages = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True).stdout.split("\f")
    r = {}
    for p in pats:
        hit = [(i + 1, re.sub(r"\s+", " ", l).strip()[:170]) for i, t in enumerate(pages) for l in t.splitlines() if re.search(p, l, re.I)]
        r[p] = dict(n=len(hit), first=hit[:4])
    return r
for name, pre, pats in Q:
    path = next(RAW.glob(pre + "*.pdf")); out[name] = scan(name, path, pats)
# JPDCL FY21-22 audit is located by content, not by either agent's manifest
for f in sorted(RAW.glob("*.pdf")):
    t = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, text=True).stdout
    if re.search(r"7,?668\.45", t): out["JPDCL audit FY21-22 " + f.stem[:12]] = scan("j", f, ["7,?668.45", "4,?792.65", "90.78 ?%", "43.26 ?%", "94.57"]); break
(HERE / "results/v1.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
for k, v in out.items():
    print("##", k)
    for p, h in v.items(): print("  ", p, h["n"], *[f"\n      p{a}: {b}" for a, b in h["first"]])
