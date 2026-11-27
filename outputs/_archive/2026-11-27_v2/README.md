# v2 results (archived 2026-11-27)

These are the **v2** runs: 27 runs, 2,700 calls, converted 2026-10-24/25. They are the numbers in the 2026-11-13 meeting pack (`reports/meeting_2026-11-13/`) and the v2 column of `reports/v3_rerun/RESULTS.md`.

They were replaced by **v3** in `outputs/<batch>/<strategy>/`. v3 is v2 with the setup anomalies fixed (refusals, few-shot examples, implied undefined, Paska quotes). Only the affected requirements were re-run (349 calls; list in `reports/v3_rerun/RERUN_LIST.md`). Everything else in v3 is the v2 output below, re-checked by Paska with curly quotes. Every v3 run was then re-scored in full.

- Layout matches `outputs/`: `<exp>_<task>_<model>/<strategy>/{conversions/manifest.jsonl, llm_rimay/, run_meta.json, scoring/}` plus each batch's `verdict.md`. The Opus-written verdicts exist only for v2.
- Not shown in the Results or Anomalies apps: they skip `_archive`. To view v2 there, point the builders at this folder: `src.dashboard.build(outputs_dir=...)` or `src.anomaly_view.collect(outputs_dir=...)`.
- To compare with v3: `python scripts/compare_v3.py`.
- The v1 runs are in `../2026-10-24_v1/`.
