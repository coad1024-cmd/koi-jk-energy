#!/usr/bin/env bash
# Usage: bash replay.sh RAW_DIR ZENODO_DIR NEW_OUTPUT_DIR AGY_PYTHON [--fetch-weather]
set -eu
test "$#" -ge 4
raw=$(realpath "$1")
hunt=$(realpath "$2")
mkdir "$3"
out=$(realpath "$3")
agy_python="$(cd "$(dirname "$4")" && pwd)/$(basename "$4")"
python=${E1_PYTHON:-python3}
here=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
mkdir -p "$scratch"/{agy,original,followup,blind}
git -C "$repo" archive c2b9a9d | tar -x -C "$scratch/agy"
git -C "$repo" archive 15c8a4c independent-validation | tar -x -C "$scratch/original"
git -C "$repo" archive 5f29d1a independent-validation | tar -x -C "$scratch/followup"
ln -s "$raw" "$scratch/agy/data/raw"
original="$scratch/original/independent-validation/checks"
followup="$scratch/followup/independent-validation/checks"
export OPENBLAS_NUM_THREADS=1

# Verify original file hashes in V3a before creating the blinded replay inputs.
"$python" -B "$followup/v3a_e1_data_audit.py" "$hunt" >"$out/v3a.log"
"$python" -B - "$hunt" "$scratch/blind" <<'PY'
from collections import defaultdict
import csv
from decimal import Decimal
from pathlib import Path
import shutil
import sys

source, blind = map(Path, sys.argv[1:])
name = "daily_energy_met_MU.csv"
field = "Jammu and Kashmir"
seen = defaultdict(dict)
with (source / name).open() as stream, (blind / name).open("w", newline="") as output:
    writer = csv.DictWriter(output, fieldnames=["Date", field])
    writer.writeheader()
    for row in csv.DictReader(stream):
        day, value = row["Date"], row[field]
        if day >= "2023-12-01" and value:
            group = seen[day]
            value = group.setdefault(Decimal(value), len(group))
        writer.writerow({"Date": day, field: value})
shutil.copyfile(source / "Jammu_and_Kashmir.csv", blind / "Jammu_and_Kashmir.csv")
PY

(cd "$scratch/agy" && "$agy_python" -B -m pytest -q -p no:cacheprovider) >"$out/agy-baseline.log"
"$python" -B "$followup/v1_source_check.py" "$raw" >"$out/v1.log"
"$python" -B "$followup/v1b_followups.py" "$raw" "$hunt" "$repo" >"$out/v1b.log"
"$agy_python" -B "$followup/v2_test_audit.py" "$scratch/agy" >"$out/v2.log"
"$python" -B "$original/v3b_e1_rule_simulation.py" "$scratch/blind" >"$out/v3b.log"
"$python" -B "$followup/v4_mathematics.py" >"$out/v4.log"
"$python" -B "$followup/v5_gate_checks.py" "$scratch/blind" >"$out/v5.log"
cp "$followup"/results/*.json "$out/"
cp "$original/results/v3b.json" "$out/v3b.json"

"$agy_python" -B "$here/validator_checks.py" "$scratch/agy" >"$out/validator.json"
"$python" -B "$here/synthetic_e1.py" "$hunt" >"$out/e1-synthetic.json"
"$python" -B "$here/thermal_cases.py" >"$out/thermal.json"
"$python" -B "$here/../mathematical-research/e1-m0/audit.py" --input-dir "$hunt" --output-dir "$out/m0"
if [ "$#" -eq 5 ] && [ "$5" = "--fetch-weather" ]; then
    if timeout 120 "$python" -B "$followup/v5_gate_checks.py" "$scratch/blind" --fetch >"$out/v5-fetch.log" 2>&1; then
        cp "$followup/results/v5.json" "$out/v5-fresh.json"
    else
        printf '%s\n' "Fresh weather check failed or timed out; inspect v5-fetch.log."
    fi
fi
