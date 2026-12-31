#!/usr/bin/env bash
# Re-run v3b (original 97.8%) and v6-v8, then compare with the committed results. About 10 minutes on 8 or more cores.
# usage: checks/run_all.sh [PYTHON]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); OLD="$HERE/../../independent-validation/checks"; PY=${1:-python3}; W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
mkdir "$W/hunt"; for f in daily_energy_met_MU.csv Jammu_and_Kashmir.csv; do curl -sSfL --retry 3 -o "$W/hunt/$f" "https://zenodo.org/api/records/14983362/files/$f/content"; done
cp -r "$HERE/results" "$W/new"; cp -r "$OLD/results" "$W/old"
for s in "$OLD/v3b_e1_rule_simulation.py" "$HERE/v6_rule_reassessment.py" "$HERE/v7_weather_proxy.py" "$HERE/v8_sample_size.py"; do echo "== $(basename "$s")"; "$PY" -B "$s" "$W/hunt" >"$W/log" 2>&1 || { cat "$W/log"; exit 1; }; done
diff -r "$W/new" "$HERE/results" && diff -r "$W/old" "$OLD/results" && echo "All results reproduce."
