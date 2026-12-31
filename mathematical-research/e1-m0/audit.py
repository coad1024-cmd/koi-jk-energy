"""Audit pinned E1 data and candidate winter folds without fitting or scoring."""

import argparse
import calendar
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
import hashlib
import io
import json
from math import cos, sin, tau
from pathlib import Path

import numpy as np


CONTRACT = Path(__file__).with_name("sources.json")
CALENDAR_COLUMNS = 9


@dataclass
class Series:
    by_day: dict
    lineage: list
    status_by_day: dict
    summary: dict


def print_json(path, document):
    path.write_text(json.dumps(document, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def csv_output(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


def calendar_days(first, last):
    return (first + timedelta(days=offset) for offset in range((last - first).days + 1))


def audit_series(data, spec, role):
    """Generalize the independent calendar audit to separate source and join states."""
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig")), strict=True)
    if not reader.fieldnames or any(reader.fieldnames.count(spec[key]) != 1 for key in ("day", "value")):
        raise ValueError("required columns missing or ambiguous")
    records = []
    groups = defaultdict(list)
    labels = Counter()
    for ordinal, row in enumerate(reader, 2):
        label = row[spec["day"]]
        try:
            day = date.fromisoformat(label or "")
            if label != day.isoformat():
                raise ValueError("noncanonical date")
        except ValueError:
            records.append([role, ordinal, label or "", "invalid_date"])
            continue
        labels[day] += 1
        token = (row[spec["value"]] or "").strip()
        status = "candidate"
        if token.casefold() in {"", "nan", "na", "n/a", "-", "null"}:
            status = "missing_value"
        else:
            try:
                value = Decimal(token)
                if not value.is_finite() or (value <= 0 if role == "weather" else value < 0):
                    status = "invalid_value"
            except InvalidOperation:
                status = "invalid_value"
        record = [role, ordinal, label, status]
        records.append(record)
        if status == "candidate":
            groups[day].append((value, record))

    usable = {}
    statuses = dict.fromkeys(labels, "no_usable_value")
    conflicts = []
    for day, candidates in sorted(groups.items()):
        if len({value for value, _ in candidates}) > 1:
            statuses[day] = "conflict"
            conflicts.append(day.isoformat())
            for _, record in candidates:
                record[-1] = "conflict"
        else:
            value, first_record = candidates[0]
            usable[day] = value
            statuses[day] = "usable"
            first_record[-1] = "selected"
            for _, record in candidates[1:]:
                record[-1] = "duplicate_equal"

    start, end = (min(labels), max(labels)) if labels else (None, None)
    return Series(usable, records, statuses, {
        "rows": len(records),
        "first_date": start,
        "last_date": end,
        "distinct_date_labels": len(labels),
        "missing_date_labels_within_file_span": (end - start).days + 1 - len(labels) if labels else 0,
        "duplicate_date_labels": sum(count > 1 for count in labels.values()),
        "conflicting_dates": conflicts,
        "row_status_counts": dict(Counter(record[-1] for record in records)),
        "usable_dates": len(usable),
        "zero_values_on_usable_dates": sum(value == 0 for value in usable.values()),
    })


def calendar_design(days):
    rows = []
    for day in days:
        fraction = (day.timetuple().tm_yday - 1) / (365 + calendar.isleap(day.year))
        rows.append([1, *(int(day.weekday() == i) for i in range(6)), sin(tau * fraction), cos(tau * fraction)])
    return np.asarray(rows, dtype=float).reshape(-1, CALENDAR_COLUMNS)


def hinge_rank_ok(design, temps, threshold):
    if not (temps.min() < threshold < temps.max()):
        return False
    augmented = np.column_stack((design, np.maximum(threshold - temps, 0)))
    return np.linalg.matrix_rank(augmented) == CALENDAR_COLUMNS + 1


def winter_designs(days, temperature, first, last):
    """Use dates and temperatures only. Reserve the newest calendar-complete covered winter."""
    windows = []
    for year in range(first.year - 1, last.year + 1):
        start, end = date(year, 12, 1), date(year + 1, 3, 1)
        if end <= first or start > last:
            continue
        training_days = [day for day in days if day < start]
        held = [day for day in days if start <= day < end]
        coverage = Counter(day.strftime("%Y-%m") for day in held)
        complete = first <= start and end - timedelta(days=1) <= last
        covered = complete and len(coverage) == 3
        design = calendar_design(training_days)
        rank = int(np.linalg.matrix_rank(design)) if training_days else 0
        training_temperature = [temperature[day] for day in training_days]
        temps = np.asarray(training_temperature, dtype=float)
        common = 0
        if training_temperature:
            lower, upper = min(training_temperature), max(training_temperature)
            common = sum(lower <= temperature[day] <= upper for day in held)
        windows.append({
            "start": start,
            "end_exclusive": end,
            "calendar_complete": complete,
            "eligible_by_month": dict(sorted(coverage.items())),
            "covered": covered,
            "training_count": len(training_days),
            "last_training_date": training_days[-1] if training_days else None,
            "training_calendar_rank": rank,
            "test_dates_within_training_temperature_range": common,
            "design": design,
            "temps": temps,
        })

    usable = []
    for window in windows:
        prior = [
            inner for inner in usable
            if inner["end_exclusive"] <= window["start"]
        ]
        window["inner_validation_starts"] = []
        window["design_eligible"] = False
        if not (
            window["covered"]
            and window["training_calendar_rank"] == CALENDAR_COLUMNS
            and window["test_dates_within_training_temperature_range"]
        ):
            continue

        # Seek a design-only witness common to the outer and all proposed inner training sets.
        # Define threshold support from the earliest such training set, never from its validation rows.
        base = prior[0]["temps"] if prior else window["temps"]
        candidates = sorted(set(base))
        middle = len(candidates) // 2
        witness = any(
            all(hinge_rank_ok(part["design"], part["temps"], threshold) for part in [*prior, window])
            for threshold in candidates[middle:] + candidates[:middle]
        )
        if witness:
            window["inner_validation_starts"] = [inner["start"] for inner in prior]
            window["design_eligible"] = bool(prior)
            usable.append(window)

    final = next((w for w in reversed(windows) if w["covered"]), None)
    development = [w for w in windows if final and w["start"] < final["start"] and w["design_eligible"]]
    return {
        "reserved_final_winter_start": final["start"] if final else None,
        "development_winter_starts": [w["start"] for w in development],
        "passes_design_only_gate": bool(final and final["design_eligible"] and development),
        "winters": [{key: value for key, value in w.items() if key not in {"design", "temps"}} for w in windows],
    }


def verify_inputs(contract, input_dir):
    series = {}
    manifest = {}
    for role, spec in contract["files"].items():
        url = f"https://zenodo.org/records/{contract['record']}/files/{spec['name']}?download=1"
        record = manifest[role] = {"file": spec["name"], "url": url, "expected": spec}
        try:
            data = (input_dir / spec["name"]).read_bytes()
        except OSError as error:
            record.update(status="unreadable", error=type(error).__name__)
            continue
        observed = {
            "bytes": len(data),
            "md5": hashlib.md5(data, usedforsecurity=False).hexdigest(),
            "sha256": hashlib.sha256(data).hexdigest(),
        }
        record["observed"] = observed
        if any(spec[key] != value for key, value in observed.items()):
            record["status"] = "digest_mismatch"
            continue
        try:
            series[role] = audit_series(data, spec, role)
        except (ValueError, csv.Error):
            record["status"] = "schema_error"
            continue
        record["status"] = "verified"
    return series, manifest


def coverage_and_join(contract, series, output):
    raw, weather, corrected = (series.get(role) for role in ("raw", "weather", "corrected"))
    if not (raw and weather and raw.status_by_day):
        return {}, {}, {}
    earliest, latest = min(raw.status_by_day), max(raw.status_by_day)
    monthly = defaultdict(Counter)
    support = defaultdict(list)
    joined = []
    exclusions = []
    primary_days, sensitivity_days = [], []
    for day in calendar_days(earliest, latest):
        month = day.strftime("%Y-%m")
        counts = monthly[month]
        counts["calendar_days"] += 1
        raw_state = raw.status_by_day.get(day, "absent_date")
        weather_state = weather.status_by_day.get(day, "absent_date")
        corrected_state = corrected.status_by_day.get(day, "absent_date") if corrected else "unavailable"
        if raw_state == weather_state == "usable":
            energy, temp = raw.by_day[day], weather.by_day[day]
            paired = corrected.by_day.get(day) if corrected else None
            joined.append([day, contract["reporting_area"], energy, temp, paired])
            support[month].append(temp)
            counts["joined"] += 1
            primary_days.append(day)
            if paired is not None:
                counts["paired_corrected"] += 1
                sensitivity_days.append(day)
        if raw_state != "usable" or weather_state != "usable" or corrected_state != "usable":
            counts[f"raw:{raw_state}"] += 1
            counts[f"weather:{weather_state}"] += 1
            counts[f"corrected:{corrected_state}"] += 1
            exclusions.append([day, raw_state, weather_state, corrected_state])

    csv_output(output / "provisional_join.csv", ("date", "reporting_area", "supplied_energy_mu", "temperature_k",
               "corrected_supplied_energy_mu"), joined)
    csv_output(output / "exclusions.csv", ("date", "raw_state", "weather_state", "corrected_state"), exclusions)
    monthly_rows = {
        month: {
            "calendar_days": counts.pop("calendar_days"),
            "joined": counts.pop("joined", 0),
            "paired_corrected": counts.pop("paired_corrected", 0),
            "states_on_exclusion_dates": dict(counts),
            "joined_temperature_min_k": min(support[month], default=None),
            "joined_temperature_max_k": max(support[month], default=None),
        }
        for month, counts in sorted(monthly.items())
    }
    primary = winter_designs(primary_days, weather.by_day, earliest, latest)
    sensitivity = winter_designs(sensitivity_days, weather.by_day, earliest, latest) if corrected else {}
    return monthly_rows, primary, sensitivity


def run(input_dir, output_dir):
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    series, manifest = verify_inputs(contract, input_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    monthly, primary, sensitivity = coverage_and_join(contract, series, output_dir)
    csv_output(output_dir / "row_lineage.csv", ("source_role", "csv_record_number", "source_date", "status"),
               (row for item in series.values() for row in item.lineage))

    blockers = dict(contract["join"]["open_gates"])
    if not {"raw", "weather"} <= series.keys():
        blockers["G-E1-01"] = "Primary input unavailable, digest mismatch or schema failure."
    if not primary.get("passes_design_only_gate"):
        blockers["G-E1-06"] = "No eligible chronological design confirmed."
    sensitivity_ready = sensitivity.get("passes_design_only_gate", False) and all(
        primary[key] == sensitivity[key] for key in ("reserved_final_winter_start", "development_winter_starts")
    )
    status = "BLOCKED" if blockers else ("READY" if sensitivity_ready else "READY WITH LIMITATIONS")
    output_digests = {}
    for name in ("row_lineage.csv", "provisional_join.csv", "exclusions.csv"):
        artifact = output_dir / name
        if artifact.is_file():
            output_digests[name] = hashlib.sha256(artifact.read_bytes()).hexdigest()
    print_json(output_dir / "manifest.json", {
        "record": contract["record"], "version": contract["version"],
        "licence": contract["licence"], "attribution": contract["attribution"], "files": manifest,
        "source_contract_sha256": hashlib.sha256(CONTRACT.read_bytes()).hexdigest(),
        "audit_csv_sha256": output_digests,
    })
    # Keep dates and Decimal statistics legible in JSON, without changing their values.
    audit = {
        "status": status, "blockers": blockers, "join_status": contract["join"]["use"],
        "reporting_area": contract["reporting_area"], "target": "reported daily supplied energy (MU)",
        "weather": "realized daily mean temperature (K)",
        "files": {role: item.summary for role, item in series.items()},
        "coverage_by_month": monthly, "primary_design": primary, "paired_corrected_design": sensitivity,
        "paired_sensitivity_preserves_outer_schedule": sensitivity_ready,
    }
    (output_dir / "audit.json").write_text(json.dumps(audit, indent=2, sort_keys=True, default=str) + "\n",
                                          encoding="utf-8")
    return status


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True, help="Fresh directory for audit artifacts")
    args = parser.parse_args()
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        parser.error("--output-dir must be empty to prevent stale outputs")
    print(run(args.input_dir, args.output_dir))
