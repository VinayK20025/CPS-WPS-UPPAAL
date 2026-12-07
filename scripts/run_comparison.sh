
#!/usr/bin/env bash

set -uo pipefail

VERIFYTA="./uppaal-5.0.0-linux64/bin/verifyta"

RUN_ID=$(date -u +"%Y%m%dT%H%M%SZ")
OUT="results/reproduced/$RUN_ID"

mkdir -p "$OUT"

# Record verifier distribution and execution time.
{
  echo "Run ID: $RUN_ID"
  echo "UPPAAL distribution: uppaal-5.0.0-linux64"
  echo "UTC start: $(date -u)"
  echo "Git commit: $(git rev-parse HEAD)"
} > "$OUT/metadata.txt"

run_model() {
  local name="$1"
  local model="$2"
  local query="$3"

  echo "======================================"
  echo "MODEL: $name"
  echo "======================================"

  mkdir -p "$OUT/$name"

  cp "$model" "$OUT/$name/"
  cp "$query" "$OUT/$name/"

  sha256sum "$model" "$query" \
    > "$OUT/$name/SHA256SUMS"

  set +e
  "$VERIFYTA" "$model" "$query" \
    2>&1 | tee "$OUT/$name/verifyta.log"

  local status=${PIPESTATUS[0]}
  set -e

  echo "$status" > "$OUT/$name/exit_code.txt"

  echo "$name,$status" >> "$OUT/exit_codes.csv"
}

run_model "Baseline" \
  "models/WDS_Baseline.xml" \
  "queries/Compare_Baseline.q"

run_model "Attack" \
  "models/WDS_Attack.xml" \
  "queries/Compare_Attack.q"

run_model "Attack_Defended" \
  "models/WDS_Attack_with_Defended_Recovery.xml" \
  "queries/Compare_Attack_Defended.q"

run_model "AssumptionAware" \
  "models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml" \
  "queries/Compare_AssumptionAware.q"

echo "UTC finish: $(date -u)" >> "$OUT/metadata.txt"

echo "======================================"
echo "ALL MODEL EXECUTIONS FINISHED"
echo "Results: $OUT"
echo "======================================"
