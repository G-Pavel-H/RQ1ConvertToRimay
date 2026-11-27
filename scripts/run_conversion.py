"""Stage 1 entry point: convert NL -> Rimay, run Paska, log, write manifest.

Reads requirements from the gold CSV (``nlText`` keyed by ``reqId``),
runs the chosen prompting strategy over each, and writes, under the run
folder named by ``--run-name``:

  * ``outputs/<run-name>/llm_rimay/<reqId>.txt``       — raw Rimay per req
  * ``outputs/<run-name>/conversions/manifest.jsonl``  — the scorer's manifest
  * ``outputs/<run-name>/run_meta.json``               — the run's sidecar
  * one MLflow run per requirement under experiment ``gold_<strategy>``

FSL exemplars are demonstrations, never scored items: any reqId that
appears in ``prompts/examples/fsl_examples.json`` is skipped defensively
(in normal operation the exemplar pool and the gold eval set do not
overlap).

With ``--units`` (the non-atomic task) the gold is a units CSV
(``data/curated/gold_units.csv``): each requirement is converted into the
number of units its gold has, and the prompt states that number.

Usage:
    python scripts/run_conversion.py --strategy zsl --run-name run2/zsl
    python scripts/run_conversion.py --units --strategy zsl --run-name exp2_units_opus/zsl \\
        --gold data/curated/gold_units.csv
        [--n-samples N] [--model ...] [--temperature 0.0]
        [--max-tokens 1024] [--n-fsl-examples 2]
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR.parent))

from src import config  # noqa: E402
from src import llm_backend  # noqa: E402
from src.gold_loader import load_gold  # noqa: E402
from src.pipeline import run_single, run_single_units  # noqa: E402
from src.prompt_builder import STRATEGIES  # noqa: E402


def _units_per_requirement(path: Path) -> dict[str, int]:
    import pandas as pd

    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    if "nUnits" not in df.columns:
        raise SystemExit(f"--units needs a units CSV with a nUnits column; {path} has none.")
    return {rid: int(n) for rid, n in df.groupby("reqId", sort=False)["nUnits"].first().items()}


def _fsl_exemplar_ids(filename: str = "fsl_examples.json") -> set[str]:
    """reqIds/ids to skip: both the exemplar ``id`` and its ``source_reqId``.

    ``source_reqId`` is the real join key, so this defends against an
    exemplar's source requirement accidentally appearing in the gold set.
    """
    path = config.PROMPTS_DIR / "examples" / filename
    if not path.is_file():
        return set()
    examples = json.loads(path.read_text(encoding="utf-8"))
    ids: set[str] = set()
    for ex in examples:
        for key in ("id", "source_reqId"):
            if ex.get(key):
                ids.add(str(ex[key]))
    return ids


def parse_args(argv=None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="NL -> Rimay conversion (Stage 1)")
    p.add_argument(
        "--strategy",
        required=True,
        choices=sorted(STRATEGIES),
        help="Prompting strategy.",
    )
    p.add_argument("--n-samples", type=int, default=None, help="Limit #requirements.")
    p.add_argument("--only", default="",
                   help="Comma-separated reqIds: convert only these (targeted re-runs).")
    p.add_argument("--model", default=config.DEFAULT_MODEL)
    p.add_argument("--temperature", type=float, default=config.DEFAULT_TEMPERATURE)
    p.add_argument("--max-tokens", type=int, default=config.DEFAULT_MAX_TOKENS)
    p.add_argument(
        "--n-fsl-examples", type=int, default=config.DEFAULT_N_FSL_EXAMPLES
    )
    p.add_argument("--gold", default=str(config.GOLD_CSV), help="Gold CSV path.")
    p.add_argument("--units", action="store_true",
                   help="Non-atomic task: convert each requirement into the number of units in the gold "
                        "(needs a units CSV with a nUnits column); the prompt states that number.")
    p.add_argument("--blind", action="store_true",
                   help="Experiment 3: the model is told neither whether the requirement is non-atomic nor how "
                        "many units to return (use the all-units gold, data/curated/gold_all_units.csv).")
    p.add_argument(
        "--backend",
        choices=["api", "subscription"],
        default=None,
        help="Where to send LLM calls: 'api' (metered ANTHROPIC_API_KEY) or "
             "'subscription' (the local claude CLI, billed to your Claude "
             f"account). Default: {config.DEFAULT_LLM_BACKEND}. Note the "
             "subscription backend cannot set temperature.",
    )
    p.add_argument(
        "--run-name",
        required=True,
        help="Output folder under outputs/, e.g. run2/zsl. Chosen by you — "
             "nothing is inferred from what already exists.",
    )
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    run_cfg = config.RunConfig(
        strategy=args.strategy,
        model=args.model,
        temperature=args.temperature,
        max_tokens=args.max_tokens,
        n_fsl_examples=args.n_fsl_examples,
        backend=llm_backend.resolve_backend(args.backend),
    )

    config.ensure_output_dirs()

    run_id = args.run_name
    run_paths = config.RunPaths(run_id)
    run_paths.ensure()

    gold = load_gold(Path(args.gold))
    if args.units and args.blind:
        raise SystemExit("--units and --blind are separate tasks; pick one.")
    exemplar_ids = _fsl_exemplar_ids() | (_fsl_exemplar_ids("fsl_units_examples.json") if args.units or args.blind else set())
    n_units = _units_per_requirement(Path(args.gold)) if args.units else {}

    items = [(r.req_id, r.nl_text) for r in gold.values()]
    if args.only:
        wanted = {s.strip() for s in args.only.split(",") if s.strip()}
        unknown = wanted - {rid for rid, _ in items}
        if unknown:
            raise SystemExit(f"--only: not in the gold: {sorted(unknown)}")
        items = [it for it in items if it[0] in wanted]
    if args.n_samples is not None:
        items = items[: args.n_samples]

    manifest_path = run_paths.manifest_path

    print(f"Stage 1 conversion — run={run_id} strategy={args.strategy} model={args.model}")
    print(f"  gold reqs: {len(gold)}  to process: {len(items)}")
    print(f"  run dir:   {run_paths.root.relative_to(config.PROJECT_ROOT)}")
    print("=" * 60)

    processed = 0
    skipped = 0
    skipped_ids = []
    with manifest_path.open("w", encoding="utf-8") as mf:
        for i, (req_id, nl_text) in enumerate(items, start=1):
            if req_id in exemplar_ids:
                skipped += 1
                skipped_ids.append(req_id)
                print(f"[{i}/{len(items)}] SKIP {req_id} (FSL exemplar)")
                continue
            if not nl_text.strip():
                skipped += 1
                skipped_ids.append(req_id)
                print(f"[{i}/{len(items)}] SKIP {req_id} (empty nlText)")
                continue
            print(f"[{i}/{len(items)}] {req_id} ...", flush=True)
            if args.units or args.blind:
                record = run_single_units(req_id, nl_text, None if args.blind else n_units[req_id],
                                          run_cfg=run_cfg, run_paths=run_paths)
                mf.write(json.dumps(record, ensure_ascii=False) + "\n")
                mf.flush()
                processed += 1
                print(f"        units {record['n_units_returned']}/{record['n_units_expected'] or '?'} "
                      f"paska_passed={[u['paska_passed'] for u in record['units']]} latency_ms={record['latency_ms']}")
                continue
            record = run_single(req_id, nl_text, run_cfg=run_cfg, run_paths=run_paths)
            mf.write(json.dumps(record, ensure_ascii=False) + "\n")
            mf.flush()
            processed += 1
            passed = record["paska_passed"]
            missing = [s for s, v in record["llm_slots"].items() if v == "missing"]
            print(
                f"        paska_passed={passed} "
                f"missing_slots={missing or '-'} "
                f"latency_ms={record['latency_ms']}"
            )

    meta = {
        "run_id": run_id,
        "strategy": args.strategy,
        "task": "blind" if args.blind else "units" if args.units else "atomic",
        "model": args.model,
        "temperature": args.temperature,
        "max_tokens": args.max_tokens,
        "n_fsl_examples": args.n_fsl_examples if args.strategy == "fsl" else None,
        "gold_csv": str(Path(args.gold)),
        "backend": run_cfg.backend,
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "n_processed": processed,
        "n_skipped": skipped,
        "skipped_ids": skipped_ids,
        "only": sorted({s.strip() for s in args.only.split(",") if s.strip()}) or None,
    }
    run_paths.meta_path.write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print("=" * 60)
    print(f"Done. run={run_id} processed={processed} skipped={skipped}")
    print(f"Run dir:  {run_paths.root}")
    print(f"Next:     python scripts/run_scoring.py --run {run_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
