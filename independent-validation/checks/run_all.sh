#!/usr/bin/env bash
# Re-run every M0 check and compare with the committed results. Existing worktrees are only read.
# usage: checks/run_all.sh RAW_PDF_DIR [PYTHON]     RAW_PDF_DIR holds <sha256>.pdf files (data/raw is gitignored)
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(git -C "$HERE" rev-parse --show-toplevel)
RAW=$(cd "$1" && pwd); PY=${2:-python3}; W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
mkdir -p "$W/agy" "$W/hunt"; git -C "$REPO" archive c2b9a9d | tar x -C "$W/agy"; ln -s "$RAW" "$W/agy/data/raw"
for f in daily_energy_met_MU.csv corrected_daily_energy_met_MU.csv Jammu_and_Kashmir.csv; do
  curl -sSfL --retry 3 -o "$W/hunt/$f" "https://zenodo.org/api/records/14983362/files/$f/content"; done   # digests asserted in v3a
cp -r "$HERE/results" "$W/before"; cd "$W"
run() { echo "== $1"; "$PY" -B "$HERE/$1" "${@:2}" >"$W/log" 2>&1 || { cat "$W/log"; exit 1; }; }
run v1_source_check.py "$RAW"; run v1b_followups.py "$RAW" "$W/hunt" "$REPO"; run v2_test_audit.py "$W/agy"
run v3a_e1_data_audit.py "$W/hunt"; run v3b_e1_rule_simulation.py "$W/hunt"; run v4_mathematics.py; run v5_gate_checks.py "$W/hunt"
diff -r "$W/before" "$HERE/results" && echo "All results reproduce."
