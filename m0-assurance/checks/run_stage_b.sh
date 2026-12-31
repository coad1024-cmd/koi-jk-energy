#!/usr/bin/env bash
# Re-run the checks behind 6_RESPONSE.md and compare with the committed results.
# v9 keeps its recorded ERA5 values; run it with --fetch to download again (slow service).
# usage: checks/run_stage_b.sh [PYTHON]    (the repository must have fetched m0-capability-assessment-agy)
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); PY=${1:-python3}; W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
curl -sSfL --retry 3 -o "$W/daily_energy_met_MU.csv" https://zenodo.org/api/records/14983362/files/daily_energy_met_MU.csv/content
cp -r "$HERE/results" "$W/before"
"$PY" -B "$HERE/v9_weather_native_grid.py" "$W" >/dev/null; "$PY" -B "$HERE/v10_response_checks.py" "$W" "$(git -C "$HERE" rev-parse --show-toplevel)" >/dev/null
diff -r "$W/before" "$HERE/results" && echo "Stage B results reproduce."
