#!/bin/bash
# v3 targeted re-runs: only the requirements hit by a setup anomaly (see
# outputs/v3fix/rerun_plan.json), with the v3 fixes (implied defined, a
# missing-action few-shot example, refusal retry, curly quotes for Paska).
# Output: outputs/v3fix/<exp>_<model>/<strategy>. Restartable: runs with a
# run_meta.json are skipped.
cd "$(dirname "$0")/.."
LOG="outputs/_logs/rerun_v3.log"; mkdir -p outputs/_logs
PY=.venv/bin/python
export ANTHROPIC_API_KEY=
say() { echo "[$(date '+%F %H:%M:%S')] $*" | tee -a "$LOG"; }
model_id() { case "$1" in haiku) echo claude-haiku-4-5-20251001;; sonnet) echo claude-sonnet-5-5;; opus) echo claude-opus-5-5;; esac; }
$PY - <<'PY' > outputs/v3fix/_jobs.txt
import json
for run, v in json.load(open("outputs/v3fix/rerun_plan.json")).items():
    print(run, ",".join(v["ids"]))
PY
while read -r RUN IDS; do
  [ -f "outputs/v3fix/$RUN/run_meta.json" ] && { say "$RUN done — skip"; continue; }
  BATCH=${RUN%/*}; S=${RUN#*/}; EXP=${BATCH%%_*}; M=${BATCH##*_}
  case "$EXP" in
    exp1) ARGS="--gold data/curated/gold_atomic.csv";;
    exp2) ARGS="--units --gold data/curated/gold_units.csv";;
    exp3) ARGS="--blind --gold data/curated/gold_all_units.csv";;
  esac
  for attempt in 1 2 3 4 5 6; do
    say "$RUN attempt $attempt ($(echo "$IDS" | tr ',' '\n' | wc -l | tr -d ' ') reqs)"
    tmp=$(mktemp)
    if $PY scripts/run_conversion.py --strategy "$S" --run-name "v3fix/$RUN" --model "$(model_id "$M")" --only "$IDS" $ARGS > "$tmp" 2>&1; then
      grep -v "INFO\|WARNING" "$tmp" >> "$LOG"; rm -f "$tmp"; say "$RUN OK"; break
    fi
    cat "$tmp" >> "$LOG"
    if grep -qi "limit" "$tmp"; then say "$RUN usage limit; sleeping 20m"; sleep 1200; else say "$RUN failed; sleeping 2m"; sleep 120; fi
    rm -f "$tmp"
  done
done < outputs/v3fix/_jobs.txt
say "=== rerun_v3 finished ==="
