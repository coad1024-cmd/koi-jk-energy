"""V2: can AGY's tests and Stage A controls fail? Works only on an exported scratch copy of c2b9a9d.
usage: v2_test_audit.py SCRATCH_COPY   (data/raw may be symlinked; it is only read)
"""
import csv, json, pathlib, re, shutil, subprocess, sys, tempfile
SRC = pathlib.Path(sys.argv[1]).resolve(); HERE = pathlib.Path(__file__).resolve().parent
assert not (SRC / ".git").exists(), "refusing to mutate a git worktree"
out = {}
sys.path.insert(0, str(SRC / "scripts"))
import stage_a_audit_validator as sv
obs = {x["id"]: x for x in map(json.loads, filter(str.strip, (SRC / "data/evidence/observations.jsonl").open()))}
fx = {"KPDCL-FY202223": (10935.0, 4418.8, 115.45), "KPDCL-FY202324": (10430.0, 5008.5, 123.61),
      "KPDCL-FY202425": (10695.20, 6580.76, 107.83), "KPDCL-FY202526": (10783.80, 7024.58, 86.02), "JPDCL-FY202122": (100.0, 60.0, 94.57)}
src = (SRC / "scripts/stage_a_audit_validator.py").read_text()
F = {}
for k, f in fx.items():
    assert all(re.search(rf"(?<![\d.]){v}0*(?!\d)", src) for v in f), k
    s = tuple(obs[f"OBS-{k}-{m}"]["value"] for m in ("NETIN", "BILLED", "COLL")); p = obs[f"OBS-{k}-PATC"]["value"]
    F[k] = dict(validator=f, store=s, equal=f == s, printed=p, uncapped_from_store=round(100 - 100 * s[1] / s[0] * s[2] / 100, 2),
                capped_from_store=round(100 - 100 * s[1] / s[0] * min(s[2], 100) / 100, 2))
out["fixtures"] = F
out["temporal_control_absurd_inputs_flagged"] = [sv.check_temporal_control("a", "b", x, y)["flagged_as_error"] for x, y in ((1, 1e9), (5, -5), (48716, 0))]

# seeded transcription errors: does the validator suite notice wrong evidence in the store?
rows = list(csv.DictReader((SRC / "systems_engineering/04_dispositions_and_traceability_matrix.csv").open()))
tests = "".join(p.read_text() for p in (SRC / "tests").glob("*.py")); have = set(re.findall(r"def (test_\w+)", tests))
ids = set()
for p in (SRC / "data/evidence").glob("*.jsonl"): ids |= {json.loads(l)["id"] for l in p.open() if l.strip()}
bad = {r["disposition_id"]: r["verification_test"] for r in rows if r["verification_test"] not in have}
cited = {f: sorted({i for r in rows for i in r[f].split(";")}) for f in ("model_ids", "evidence_ids", "gap_ids")}
out["traceability"] = dict(rows=len(rows), distinct_tests=len({r["verification_test"] for r in rows}), rows_with_missing_test=len(bad), missing=bad,
    **{f"{f}_unresolved": [i for i in v if i not in ids] for f, v in cited.items()}, **{f"{f}_cited": len(v) for f, v in cited.items()})

MUT = {
 "store: JPDCL collection efficiency 90.78 -> 190.78": ("data/evidence/observations.jsonl", '"value": 90.78', '"value": 190.78'),
 "store: KPDCL FY24-25 net input 10695.2 -> 20695.2": ("data/evidence/observations.jsonl", '"value": 10695.2', '"value": 20695.2'),
 "spec SE-5: thermal exponent 2m -> m": ("systems_engineering/05_research_questions_and_model_specs.md", "K(t)^{2m}", "K(t)^{m}"),
 "spec SE-5: censored tail S_t -> y_t": ("systems_engineering/05_research_questions_and_model_specs.md", r"1 - F_D(S_t \mid x_t)", r"1 - F_D(y_t \mid x_t)"),
 "spec SE-5: drop left truncation": ("systems_engineering/05_research_questions_and_model_specs.md", r" - \ln S(e_i; \theta)", ""),
 "validator: cap applied the wrong way": ("scripts/stage_a_audit_validator.py", "b * min(c, 1.0)", "b * max(c, 1.0)"),
 "matrix: cite nonexistent model": ("systems_engineering/04_dispositions_and_traceability_matrix.csv", "MOD-SURVIVAL-M3", "MOD-DOES-NOT-EXIST")}
M = {}
for name, (f, a, b) in MUT.items():
    with tempfile.TemporaryDirectory() as t:
        d = pathlib.Path(t) / "c"; shutil.copytree(SRC, d, symlinks=True)
        x = (d / f).read_text(); assert a in x, name
        (d / f).write_text(x.replace(a, b))
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=d, capture_output=True, text=True)
        M[name] = dict(detected=r.returncode != 0, summary=r.stdout.strip().splitlines()[-1].split(" in ")[0])
out["mutations"] = M
(HERE / "results/v2.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
