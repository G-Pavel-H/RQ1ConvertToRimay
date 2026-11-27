"""v2 vs v3 per run: incompleteness hits / false alarms, implied over-flagging,
Paska (all smells and structural only), refusals, unit counts, cosine.

Reads v2 from outputs/_archive/2026-11-27_v2/<run> and v3 from outputs/<run>
(before promotion: outputs/<run> and outputs/v3/<run>); writes a JSON table to stdout or --out.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR.parent))
from merge_v3 import OUT, RUNS, V2  # noqa: E402

STYLE = {"Passive voice", "Not precise verb"}


def summarise(path: Path) -> dict:
    r = json.loads(path.read_text(encoding="utf-8"))
    reqs = r["requirements"]
    inc = [q for q in reqs if q["gold_overall"]]
    comp = [q for q in reqs if not q["gold_overall"]]
    implied_fa = sum(1 for q in reqs for k in ("actor", "modalVerb")
                     if q["gold_slots"][k] in ("implied", "present") and q["llm_slots"].get(k) == "missing")
    paska = [q for q in reqs if q.get("paska_passed") is not None]
    structural_ok = sum(1 for q in paska if not any(s["smell"] not in STYLE for s in q.get("paska_smells") or []))
    anoms = r.get("anomalies", {}).get("counts", {})
    units = r.get("units") or {}
    cos = r["conversion_quality"]["similarity"]["llm_vs_human"]["cosine"]["mean"]
    return {
        "n": len(reqs),
        "hits": sum(1 for q in inc if q["llm_overall"]), "n_inc": len(inc),
        "false_alarms": sum(1 for q in comp if q["llm_overall"]), "n_comp": len(comp),
        "implied_overflag": implied_fa,
        "paska_pass": sum(1 for q in paska if q["paska_passed"]) / len(paska) if paska else None,
        "paska_structural_pass": structural_ok / len(paska) if paska else None,
        "no_block": anoms.get("no_block", 0),
        "exact_count": units.get("exactCount"),
        "nonatomic_f1": (units.get("nonAtomicDetection") or {}).get("f1"),
        "cosine": cos,
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=None)
    args = p.parse_args(argv)
    table = {}
    for run in RUNS:
        v2 = V2 / run / "scoring" / "results.json"
        # After promotion v3 is the current run under outputs/.
        v3 = OUT / run / "scoring" / "results.json" if V2 != OUT else OUT / "v3" / run / "scoring" / "results.json"
        if v2.is_file() and v3.is_file():
            table[run] = {"v2": summarise(v2), "v3": summarise(v3)}
    text = json.dumps(table, indent=1)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
