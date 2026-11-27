"""Build the v3 runs: v2 output with the targeted v3 re-runs swapped in.

For each of the 27 v2 runs, writes ``outputs/v3/<run>/``:

* every requirement re-run in ``outputs/v3fix/<run>`` (the setup-anomaly
  re-runs, see ``outputs/v3fix/rerun_plan.json``) replaces its v2 record
  (``"v3": "rerun"``);
* every other record is kept as v2 returned it (``"v3": "kept"``), except
  that a unit whose stripped text contains straight quotes is re-checked by
  Paska with curly quotes (the v3 Paska fix), keeping the v2 verdict in
  ``paska_v2_passed``.

Then scores each v3 run with ``scripts/run_scoring.py``. The v2 runs are not
touched.

Usage:  python scripts/merge_v3.py [--no-score]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR.parent))

from src import config  # noqa: E402
from src.paska_runner import run_paska  # noqa: E402
from src.pipeline import extract_smells  # noqa: E402

RUNS = [f"{e}_{m}/{s}" for e in ("exp1_atomic", "exp2_units", "exp3_blind")
        for m in ("haiku", "sonnet", "opus") for s in ("zsl", "fsl", "cot")]
OUT = config.PROJECT_ROOT / "outputs"
# v2 lives in the archive once v3 is promoted (scripts/promote_v3.py).
_ARCH = OUT / "_archive" / "2026-11-27_v2"
V2 = _ARCH if _ARCH.is_dir() else OUT


def _read(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def merge(run: str) -> dict:
    orig = _read(V2 / run / "conversions" / "manifest.jsonl")
    fix_path = OUT / "v3fix" / run / "conversions" / "manifest.jsonl"
    fix = {r["reqId"]: r for r in _read(fix_path)} if fix_path.is_file() else {}

    out, todo = [], []
    for rec in orig:
        if rec["reqId"] in fix:
            out.append({**fix[rec["reqId"]], "v3": "rerun"})
            continue
        r = json.loads(json.dumps(rec))
        r["v3"] = "kept"
        targets = r["units"] if "units" in r else [r]
        for i, obj in enumerate(targets, start=1):
            text = obj.get("rimay_stripped") or ""
            if '"' in text:
                todo.append((f"{r['reqId']}__{i}", text, obj))
        out.append(r)

    requoted = changed = 0
    if todo:
        res = run_paska([(k, t) for k, t, _ in todo], source="rimay")
        for key, _text, obj in todo:
            pr = res.get(key)
            if pr is None:
                continue
            smells = extract_smells(pr)
            new = len(smells) == 0
            obj["paska_v2_passed"] = obj.get("paska_passed")
            changed += obj["paska_v2_passed"] is not None and obj["paska_v2_passed"] != new
            obj["paska_passed"], obj["paska_smells"], obj["paska_requoted"] = new, smells, True
            requoted += 1

    run_dir = OUT / "v3" / run
    (run_dir / "conversions").mkdir(parents=True, exist_ok=True)
    with (run_dir / "conversions" / "manifest.jsonl").open("w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    meta = json.loads((V2 / run / "run_meta.json").read_text(encoding="utf-8"))
    meta["run_id"] = f"v3/{run}"
    meta["v3"] = {"rerun": sorted(fix), "kept": len(orig) - len(fix),
                  "paska_requoted_units": requoted, "paska_verdict_changed": changed}
    (run_dir / "run_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
                                           encoding="utf-8")
    return meta["v3"]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--no-score", action="store_true")
    args = p.parse_args(argv)
    for run in RUNS:
        info = merge(run)
        print(f"{run:24} rerun={len(info['rerun']):2} kept={info['kept']:2} "
              f"paska requoted={info['paska_requoted_units']:3} changed={info['paska_verdict_changed']}", flush=True)
        if not args.no_score:
            subprocess.run([sys.executable, str(THIS_DIR / "run_scoring.py"), "--run", f"v3/{run}",
                            "--no-dashboard"], check=True, stdout=subprocess.DEVNULL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
