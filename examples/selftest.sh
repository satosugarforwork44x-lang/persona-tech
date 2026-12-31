#!/usr/bin/env bash
# Self-test: profile the app and pick personas, generate them, run their tasks on the demo, scan screens, score issues.
set -euo pipefail
cd "$(dirname "$0")"
OUT=${OUT:-/tmp/pt-selftest}; mkdir -p "$OUT"
BASE="file://$(pwd)/demo/index.html#/"
# 0. app profile -> which archetypes apply (and a spec skeleton)
python3 ../scripts/profile_app.py profiles/demo_calculator.json -o "$OUT/selection.json" --md "$OUT/SELECTION.md" --spec "$OUT/spec.profile.json"
python3 ../scripts/make_personas.py "$OUT/spec.profile.json" -o "$OUT/personas.profile.json"
# 1. task personas (hand-written spec with tasks and expectations)
python3 ../scripts/make_personas.py spec.example.json --edge edge.example.json -o "$OUT/personas.json"
python3 ../scripts/run_tasks.py "$OUT/personas.json" adapter_demo.py --base "$BASE" --json "$OUT/runs.json" -o "$OUT/RUN.md" || true  # the demo keeps two defects on purpose
grep -q "^# Task run" "$OUT/RUN.md" || { echo "run_tasks did not write its report"; exit 1; }
# control: the product is broken on purpose; every run must notice (references/verification.md)
python3 ../scripts/run_tasks.py "$OUT/personas.json" adapter_demo.py --base "$BASE" --control -o "$OUT/CONTROL.md"
python3 ../scripts/ux_scan.py --base "$BASE" --routes-file routes.example.json --selector "#view" --badge-selector ".src" --tabs -o "$OUT/scan.json"
python3 ../scripts/profile_app.py profiles/demo_calculator.json --from-scan "$OUT/scan.json" -o "$OUT/selection.scan.json"
python3 ../scripts/score.py "$OUT/personas.json" "$OUT/scan.json" --facts facts.example.json --runs "$OUT/runs.json" --review review.example.json -o "$OUT/SCORE.md"
python3 ../scripts/score.py "$OUT/personas.profile.json" "$OUT/scan.json" --facts facts.example.json -o "$OUT/SCORE.profile.md"
echo "reports in $OUT"

# markers named in expectations but never returned are reported (a never-emitted must_not would pass untested)
python3 - <<'PY'
import sys
sys.path.insert(0, "../scripts")
import run_tasks as m
ps = [{"expect": {"must": ["[result]"], "must_not": ["[error]", "[leak]"]}}]
rows = [{"seen": ["[result]", "[error]"]}]
never = m.marker_coverage(ps, rows)
assert len(never) == 1 and "[leak]" in never[0] and "passed in every run" in never[0], never
assert m.marker_coverage(ps, rows, {"[result]", "[error]", "[leak]"}) == [], "declared markers that did not happen are fine"
d = m.marker_coverage(ps, rows, {"[result]", "[error]"})
assert len(d) == 1 and "MARKERS do not include it" in d[0], d
print("markers ok: expectation markers no run returned are flagged, and those the adapter cannot emit are named")
PY

python3 ../scripts/check_docs.py
