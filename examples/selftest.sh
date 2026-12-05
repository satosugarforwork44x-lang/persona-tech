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
python3 ../scripts/run_tasks.py "$OUT/personas.json" adapter_demo.py --base "$BASE" --json "$OUT/runs.json" -o "$OUT/RUN.md" || true
python3 ../scripts/ux_scan.py --base "$BASE" --routes-file routes.example.json --selector "#view" --badge-selector ".src" --tabs -o "$OUT/scan.json"
python3 ../scripts/profile_app.py profiles/demo_calculator.json --from-scan "$OUT/scan.json" -o "$OUT/selection.scan.json"
python3 ../scripts/score.py "$OUT/personas.json" "$OUT/scan.json" --facts facts.example.json --runs "$OUT/runs.json" -o "$OUT/SCORE.md"
python3 ../scripts/score.py "$OUT/personas.profile.json" "$OUT/scan.json" --facts facts.example.json -o "$OUT/SCORE.profile.md"
echo "reports in $OUT"
