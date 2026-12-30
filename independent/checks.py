"""Check independent handover records and reproduce selected source-data checks."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import date, timedelta
import hashlib
import io
import json
from pathlib import Path
import re
from statistics import correlation, mean
import subprocess
import sys
from urllib.request import Request, urlopen
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from evidence_schema import (  # noqa: E402
    Assumption, Claim, Dataset, ManifestEntry, Observation, ResearchGap,
)

HUNT_COMMIT = "888794c99937af0b338ebb5021207c4e326257fd"
HUNT_FILES = ("hunt-met-csv", "hunt-peak-met-csv", "hunt-peak-unmet-csv")
HUNT_PREDICTION_FILES = ("hunt-outputs", "hunt-splits", "hunt-evaluation-notebook")
REPRODUCTION_ARTIFACTS = (*HUNT_FILES, *HUNT_PREDICTION_FILES, "jpdcl-saifi-oct")
SCHEMAS = {
    "OBS": Observation,
    "DS": Dataset,
    "CLM": Claim,
    "ASM": Assumption,
    "GAP": ResearchGap,
}
RECORD_FILES = (
    "sources", "search_log", "screening", "models", "datasets", "deployments",
    "evidence", "opportunities", "expert_questions",
)


def read_rows(name):
    path = HERE / f"{name}.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def verify_records():
    manifest = read_rows("acquisition_manifest")
    acquisitions = {row["slug"]: row for row in manifest}
    assert len(acquisitions) == len(manifest)
    artifact_hashes = {row["sha256"] for row in manifest if "sha256" in row}
    assert all(re.fullmatch(r"[0-9a-f]{64}", h) for h in artifact_hashes)
    native_acquisitions = [row for row in manifest if "source_tier" in row]
    for row in native_acquisitions:
        ManifestEntry.model_validate(row)

    records = {}
    counts = {}
    for name in RECORD_FILES:
        rows = read_rows(name)
        counts[name] = len(rows)
        for row in rows:
            assert row["id"] not in records, row["id"]
            records[row["id"]] = row
    known = set(records) | artifact_hashes
    assert {row["source_ref"] for row in manifest if "source_ref" in row} <= known
    for row in records.values():
        record_id = row["id"]
        for field in ("source_refs", "evidence_refs", "search_log_refs", "related_refs",
                      "conflicts_with", "attached_to", "observation_ids", "source_artifacts"):
            assert set(row.get(field, [])) <= known, (record_id, field)
        for field in ("source_ref", "search_log_ref", "artifact_sha256"):
            value = row.get(field)
            assert value is None or value in known, (record_id, field, value)
        assert set(row.get("acquisition_refs", [])) <= acquisitions.keys(), record_id
        if row.get("record_type"):
            SCHEMAS[row["record_type"]].model_validate(row)
        if row.get("record_type") == "DS":
            path = HERE.parent / row["path"]
            assert sha256(path.read_bytes()) == row["sha256"], record_id
            assert len(json.loads(path.read_text())["daily_release_files"]) == row["row_count"]

    for name in ("verification_results.json", "handover.json"):
        result = json.loads((HERE / name).read_text())
        assert set(result.get("source_refs", [])) <= known, name
        for section in result.get("sections", {}).values():
            assert set(section) <= known, (name, section)
    print(json.dumps({"record_counts": counts, "acquisitions": len(manifest),
                      "architecture_b_manifest_entries": len(native_acquisitions)}, indent=2))


def acquire(row):
    url = row["requested_url"]
    if row["slug"] in HUNT_PREDICTION_FILES:
        url = url.replace("/master/", f"/{HUNT_COMMIT}/")
    request = Request(url, headers={"User-Agent": "Mozilla/5.0 (Independent research verification)"})
    with urlopen(request, timeout=35) as response:
        data = response.read()
    checksum = sha256(data)
    if checksum != row["sha256"]:
        raise ValueError(f"{row['slug']} returned different bytes at {url}")
    return row["slug"], data


def audit_calendar(data):
    rows = list(csv.DictReader(io.StringIO(data.decode())))
    counts = Counter(date.fromisoformat(row["Date"]) for row in rows)
    values = defaultdict(set)
    for row in rows:
        values[row["Date"]].add(row["Jammu and Kashmir"])
    first, last = min(counts), max(counts)
    span = (last - first).days + 1
    missing_years = Counter(
        (first + timedelta(days=i)).year
        for i in range(span)
        if first + timedelta(days=i) not in counts
    )
    return {
        "start": first.isoformat(),
        "end": last.isoformat(),
        "rows": len(rows),
        "distinct_dates": len(counts),
        "missing_dates": span - len(counts),
        "missing_by_year": {str(year): n for year, n in missing_years.items()},
        "duplicate_dates": sum(n > 1 for n in counts.values()),
        "conflicting_duplicate_dates": sum(len(seen) > 1 for seen in values.values()),
    }


def error_metrics(pairs):
    observed, predicted = zip(*pairs)
    centre = mean(observed)
    sse = sum((actual - model) ** 2 for actual, model in pairs)
    sst = sum((actual - centre) ** 2 for actual in observed)
    return {
        "rows": len(pairs),
        "pearson_r_squared": round(correlation(observed, predicted) ** 2, 9),
        "coefficient_of_determination": round(1 - sse / sst, 9),
        "rmse": round((sse / len(pairs)) ** 0.5, 9),
    }


def audit_predictions(artifacts):
    predicted = list(csv.DictReader(io.StringIO(artifacts["hunt-outputs"].decode())))
    splits = list(csv.DictReader(io.StringIO(artifacts["hunt-splits"].decode())))
    assert [row["date"] for row in predicted] == [row["date"] for row in splits]
    results = {"test": [], "DJF_test": []}
    for row, split in zip(predicted, splits, strict=True):
        if split["test"] != "1":
            continue
        pair = float(row["observed"]), float(row["predicted"])
        results["test"].append(pair)
        if date.fromisoformat(row["date"]).month in (12, 1, 2):
            results["DJF_test"].append(pair)

    notebook = json.loads(artifacts["hunt-evaluation-notebook"])
    values = [
        line.strip().split(",")[1:]
        for cell in notebook["cells"]
        for output in cell.get("outputs", [])
        for line in output.get("text", [])
        if line.startswith("Jammu & Kashmir,")
    ]
    assert len(values) == 1
    return {
        "pin": HUNT_COMMIT,
        "split_counts": {key: sum(s[key] == "1" for s in splits) for key in ("train", "test", "val")},
        "released_prediction_csv_metrics": {key: error_metrics(pairs) for key, pairs in results.items()},
        "notebook_summary_pearson_r_squared": dict(zip(("xgboost", "dense_nn", "linear"), map(float, values[0]), strict=True)),
    }


def audit_feeder_report(data):
    with TemporaryDirectory() as scratch:
        pdf = Path(scratch) / "report.pdf"
        pdf.write_bytes(data)
        result = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True, text=True)
    pattern = re.compile(
        r"^\s*JPDCL.*?\s(\d+):(\d\d):(\d\d)\s+(\d+)\s+([\d.,]+)\s+([\d.,]+)\s*$"
    )
    factors = []
    duration_matches = 0
    for line in result.stdout.splitlines():
        match = pattern.match(line)
        if not match:
            continue
        hours, minutes, seconds, count = map(int, match.groups()[:4])
        elapsed = hours + minutes / 60 + seconds / 3600
        if not count or not elapsed:
            continue
        saidi, saifi = [float(value.replace(",", "")) for value in match.groups()[4:]]
        factor = saifi / count
        factors.append(factor)
        # This tolerance checks the numerical signature of rounded outage times.
        if abs(saidi - elapsed * factor) / max(factor, 1) <= 2 / 3600:
            duration_matches += 1
    return {
        "parsed_rows_nonzero_duration_and_count": len(factors),
        "integer_saifi_to_count_ratio": sum(value.is_integer() for value in factors),
        "weighted_duration_matches": duration_matches,
        "effective_factor_min": min(factors),
        "effective_factor_max": max(factors),
    }


def run_checks(artifacts):
    return {
        "source_refs": ["SRC-CODEX-hunt-data", "SRC-CODEX-hunt-code", "SRC-CODEX-jpdcl-rel",
                        "SRC-CODEX-cag2011", "SRC-CODEX-cea-generation", "SRC-CODEX-jerc-2025"],
        "daily_release_files": {slug: audit_calendar(artifacts[slug]) for slug in HUNT_FILES},
        "released_model_artifacts": audit_predictions(artifacts),
        "jpdcl_feeder_report": audit_feeder_report(artifacts["jpdcl-saifi-oct"]),
        "audited_table_arithmetic": {
            "cag_tables_1_4_13_14_FY2010_11": {
                "count_divided_by_year_end_stock_percent": round(100 * 15394 / 34586, 6),
                "assigned_overload_share_percent": round(100 * 9310 / 15394, 6),
            },
            "cea_generation_table_5_FY2024_25_combined_JK_Ladakh": {
                "reported_energy_required_minus_supplied_MU": 20374 - 20283,
                "difference_of_reported_peaks_MW": 3236 - 2836,
            },
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reproduce", action="store_true", help="Download archived public source files and check metrics.")
    parser.add_argument("--local-sources", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    reference_file = HERE / "verification_results.json"
    if args.local_sources:
        suffix = {slug: ".html" for slug in (*HUNT_FILES, *HUNT_PREDICTION_FILES)}
        suffix["jpdcl-saifi-oct"] = ".pdf"
        artifacts = {slug: (args.local_sources / (slug + suffix[slug])).read_bytes()
                     for slug in REPRODUCTION_ARTIFACTS}
        reference_file.write_text(json.dumps(run_checks(artifacts), indent=2) + "\n")
        return

    verify_records()
    if args.reproduce:
        manifest = {row["slug"]: row for row in read_rows("acquisition_manifest")}
        with ThreadPoolExecutor(max_workers=4) as pool:
            artifacts = dict(pool.map(acquire, (manifest[slug] for slug in REPRODUCTION_ARTIFACTS)))
        outcome = run_checks(artifacts)
        if outcome != json.loads(reference_file.read_text()):
            raise ValueError("Reproduced measurements differ from the committed verification results")
        print("Public source digests and all data checks match.")


if __name__ == "__main__":
    main()
