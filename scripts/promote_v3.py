"""One-off (2026-11-27): make v3 the current results; archive v2.

Run after ``python scripts/merge_v3.py --no-score`` has built ``outputs/v3/``.

1. Moves the 9 v2 batches ``outputs/exp*_<model>/`` (3 strategies each, plus the
   batch ``verdict.md``) to ``outputs/_archive/2026-11-27_v2/``.
2. Installs each merged v3 run (``outputs/v3/<run>``) at ``outputs/<run>``:
   manifest, run_meta (run_id fixed, archive path recorded) and ``llm_rimay/``
   (v2 files with the re-run files from ``outputs/v3fix`` copied over).
   Removes the ``outputs/v3`` staging folder.
3. Re-scores every run in full and rebuilds the Results dashboard and the
   Anomalies viewer.

Refuses to run twice (the archive folder must not exist yet).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR.parent))

from merge_v3 import OUT, RUNS  # noqa: E402

ARCHIVE = OUT / "_archive" / "2026-11-27_v2"
BATCHES = sorted({r.split("/")[0] for r in RUNS})


def main() -> int:
    if ARCHIVE.exists():
        raise SystemExit(f"{ARCHIVE} already exists; v3 was already promoted.")
    missing = [r for r in RUNS if not (OUT / "v3" / r / "conversions" / "manifest.jsonl").is_file()]
    if missing:
        raise SystemExit(f"Merged v3 runs missing (run merge_v3.py first): {missing}")

    ARCHIVE.mkdir(parents=True)
    for b in BATCHES:
        shutil.move(str(OUT / b), str(ARCHIVE / b))
    print(f"archived {len(BATCHES)} v2 batches -> {ARCHIVE.relative_to(OUT.parent)}")

    for run in RUNS:
        src, dst, v2 = OUT / "v3" / run, OUT / run, ARCHIVE / run
        dst.mkdir(parents=True)
        shutil.copytree(src / "conversions", dst / "conversions")
        meta = json.loads((src / "run_meta.json").read_text(encoding="utf-8"))
        meta["run_id"] = run
        meta["v2_archive"] = str(v2.relative_to(OUT.parent))
        (dst / "run_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if (v2 / "llm_rimay").is_dir():
            shutil.copytree(v2 / "llm_rimay", dst / "llm_rimay")
        fix = OUT / "v3fix" / run / "llm_rimay"
        if fix.is_dir():
            (dst / "llm_rimay").mkdir(exist_ok=True)
            for f in fix.iterdir():
                shutil.copy2(f, dst / "llm_rimay" / f.name)
    shutil.rmtree(OUT / "v3")
    print("installed 27 v3 runs; removed outputs/v3")

    py = sys.executable
    for run in RUNS:
        subprocess.run([py, str(THIS_DIR / "run_scoring.py"), "--run", run, "--no-dashboard"],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"scored {run}", flush=True)
    subprocess.run([py, str(THIS_DIR / "build_dashboard.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([py, str(THIS_DIR / "build_anomalies.py"), "--no-open"], check=True, stdout=subprocess.DEVNULL)
    print("rebuilt outputs/dashboard.html and outputs/anomalies.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
