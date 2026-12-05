#!/usr/bin/env bash
# Self-test: generate personas, run their tasks on the demo, scan screens, score issues.
set -euo pipefail
cd "$(dirname "$0")"
OUT=${OUT:-/tmp/pt-selftest}; mkdir -p "$OUT"
BASE="file://$(pwd)/demo/index.html#/"
python3 ../scripts/make_personas.py spec.example.json --edge edge.example.json -o "$OUT/personas.json"
python3 ../scripts/run_tasks.py "$OUT/personas.json" adapter_demo.py --base "$BASE" --json "$OUT/runs.json" -o "$OUT/RUN.md" || true
python3 ../scripts/ux_scan.py --base "$BASE" --routes-file routes.example.json --selector "#view" --badge-selector ".src" --tabs -o "$OUT/scan.json"
python3 ../scripts/score.py "$OUT/personas.json" "$OUT/scan.json" --facts facts.example.json --runs "$OUT/runs.json" -o "$OUT/SCORE.md"
echo "reports in $OUT"
