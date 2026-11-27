# v3 targeted re-runs: results

Run on 2026-11-26/27. 349 calls (of 2,700) re-run with the setup fixes; everything else kept from v2. Exact list: `RERUN_LIST.md`. Raw numbers: `comparison.json`.

## Fixes
1. **Refusals:** detected (text or `stop_reason: refusal`) and retried up to 3 times; a call that keeps refusing returns no Rimay. On the 900 saved replies the detector catches exactly the 3 known refusals. In v3 all 3 converted at the first attempt.
2. **Few-shot:** example 3 (#312) is replaced by the guide's worked example 2 ("The notification experience needs improvement." → `the App must <MISSING_ACTION>`). No unused corpus request has a missing action.
3. **Implied:** the system prompt now gives the guide's Present / Implied / Missing definitions (actor obvious → "the App"; wish → "must"; no behaviour named → `<MISSING_ACTION>`). The zero-shot, few-shot and CoT templates match it.
4. **Paska:** straight quotes become curly before Paska. Smells are split into structural and style (passive voice, imprecise verb). Kept units with quotes were re-checked; 19 verdicts changed across the 27 runs.

## Headline
- **False alarms are gone.** Exp 3: Sonnet zsl 54 → 2, Sonnet CoT 43 → 3, Opus zsl 52 → 5, Opus CoT 62 → 4 (of 73 complete units). Exp 1 and Exp 2: every run is now 0.
- **Real detection is unchanged.** v2's hits on the 4 gold-incomplete requirements were 45 of 72, but only 21 flagged the action, the slot that is actually missing. The rest were incomplete only because the model flagged the actor or modal verb on everything. v3 has 22 hits, all with the action flagged. So v2's 4/4 for Sonnet and Opus came from over-flagging, not detection.
- **What is still missed:** #592 and #496 (each flagged in 1 of 18 runs) and #1504 (10 of 18). The models take the action from the title ("support emoji", "change the maximum size of MMS"). The gold (annotator majority) reads the description, which names no behaviour; the guide and the prompt say nothing about titles. #83 (no description) is flagged in 10 of 18.
- **Few-shot:** hits Haiku Exp 1 0 → 2, Opus Exp 1 and Exp 3 0 → 1; no new false alarms on the re-run requirements.
- **Paska pass rises with the fixes**, mostly because placeholders that Paska can't parse are gone: e.g. Exp 3 Sonnet zsl 27% → 91%, Opus CoT 18% → 68%. Structural-only pass is 69–98% in v3.
- **Conversion quality is the same or better:** cosine to the annotators rises for every Sonnet and Opus zero-shot and CoT run (e.g. Exp 1 Opus CoT .66 → .77); few-shot is unchanged.
- **Unit counts (model shortfall, not re-run) are unchanged.** In Exp 2, Haiku zsl returned 7 units for #802 when told 6.

## Per run (v2 → v3)

| Run | Hits (of 4) | False alarms | Implied over-flags | Paska pass | Paska structural | Cosine |
|---|---|---|---|---|---|---|
| `exp1_atomic_haiku/zsl` | 2 → 1 | 1 → 0 (of 31) | 2 → 2 | 80% → 77% | 89% → 89% | 0.67 → 0.68 |
| `exp1_atomic_haiku/fsl` | 0 → 2 | 0 → 0 (of 31) | 0 → 0 | 71% → 66% | 89% → 83% | 0.77 → 0.78 |
| `exp1_atomic_haiku/cot` | 3 → 2 | 3 → 0 (of 31) | 10 → 1 | 71% → 80% | 77% → 89% | 0.64 → 0.67 |
| `exp1_atomic_sonnet/zsl` | 3 → 2 | 11 → 0 (of 31) | 23 → 0 | 46% → 71% | 51% → 83% | 0.68 → 0.73 |
| `exp1_atomic_sonnet/fsl` | 1 → 1 | 0 → 0 (of 31) | 0 → 0 | 83% → 80% | 86% → 86% | 0.79 → 0.78 |
| `exp1_atomic_sonnet/cot` | 3 → 1 | 15 → 0 (of 31) | 27 → 0 | 43% → 80% | 46% → 89% | 0.69 → 0.75 |
| `exp1_atomic_opus/zsl` | 4 → 1 | 17 → 0 (of 31) | 37 → 0 | 40% → 83% | 46% → 91% | 0.68 → 0.75 |
| `exp1_atomic_opus/fsl` | 0 → 1 | 0 → 0 (of 31) | 0 → 0 | 89% → 83% | 91% → 89% | 0.77 → 0.77 |
| `exp1_atomic_opus/cot` | 4 → 0 | 29 → 0 (of 31) | 49 → 0 | 0% → 71% | 0% → 86% | 0.66 → 0.77 |
| `exp2_units_haiku/zsl` | — | 12 → 0 (of 42) | 12 → 0 | 69% → 74% | 76% → 81% | 0.73 → 0.77 |
| `exp2_units_haiku/fsl` | — | 0 → 0 (of 42) | 0 → 0 | 79% → 83% | 90% → 95% | 0.86 → 0.86 |
| `exp2_units_haiku/cot` | — | 0 → 0 (of 42) | 0 → 0 | 60% → 62% | 79% → 81% | 0.73 → 0.73 |
| `exp2_units_sonnet/zsl` | — | 15 → 0 (of 42) | 23 → 0 | 64% → 90% | 69% → 95% | 0.76 → 0.80 |
| `exp2_units_sonnet/fsl` | — | 0 → 0 (of 42) | 0 → 0 | 95% → 98% | 95% → 98% | 0.83 → 0.83 |
| `exp2_units_sonnet/cot` | — | 18 → 0 (of 42) | 34 → 0 | 45% → 83% | 55% → 93% | 0.77 → 0.82 |
| `exp2_units_opus/zsl` | — | 15 → 0 (of 42) | 23 → 0 | 64% → 95% | 67% → 98% | 0.77 → 0.81 |
| `exp2_units_opus/fsl` | — | 0 → 0 (of 42) | 0 → 0 | 88% → 90% | 90% → 93% | 0.89 → 0.89 |
| `exp2_units_opus/cot` | — | 34 → 0 (of 42) | 48 → 0 | 21% → 62% | 24% → 69% | 0.77 → 0.86 |
| `exp3_blind_haiku/zsl` | 4 → 1 | 13 → 7 (of 73) | 20 → 10 | 80% → 79% | 86% → 88% | 0.69 → 0.70 |
| `exp3_blind_haiku/fsl` | 1 → 1 | 1 → 1 (of 73) | 2 → 2 | 83% → 84% | 87% → 88% | 0.83 → 0.82 |
| `exp3_blind_haiku/cot` | 3 → 4 | 13 → 6 (of 73) | 28 → 12 | 68% → 76% | 83% → 92% | 0.65 → 0.67 |
| `exp3_blind_sonnet/zsl` | 4 → 1 | 54 → 2 (of 73) | 94 → 4 | 27% → 91% | 28% → 96% | 0.70 → 0.78 |
| `exp3_blind_sonnet/fsl` | 1 → 1 | 0 → 0 (of 73) | 0 → 0 | 88% → 90% | 92% → 94% | 0.83 → 0.83 |
| `exp3_blind_sonnet/cot` | 4 → 1 | 43 → 3 (of 73) | 75 → 6 | 41% → 91% | 42% → 97% | 0.70 → 0.77 |
| `exp3_blind_opus/zsl` | 4 → 0 | 52 → 5 (of 73) | 88 → 8 | 30% → 88% | 34% → 97% | 0.69 → 0.76 |
| `exp3_blind_opus/fsl` | 0 → 1 | 3 → 3 (of 73) | 6 → 6 | 88% → 88% | 93% → 93% | 0.78 → 0.78 |
| `exp3_blind_opus/cot` | 4 → 1 | 62 → 4 (of 73) | 97 → 8 | 18% → 68% | 19% → 73% | 0.69 → 0.77 |

## Caveats
- **Targeted, not full.** Requirements that weren't re-run keep their v2 output, which was produced with the old prompt. The implied fix can only lower over-flagging, so this matters little there. The new missing-action example could make few-shot flag some complete requirements that were not re-run; only a full re-run of the 6 few-shot runs (255 calls) would show that.
- The subscription backend can't set temperature, so a re-run also carries run-to-run noise.
- Haiku is still 4.5, against Sonnet and Opus 5.5.

## Files
- Code: `src/llm_converter.py` (refusal), `src/paska_runner.py` (curly quotes), `scripts/run_conversion.py` (`--only`), `scripts/merge_v3.py`, `scripts/compare_v3.py`, `bin/rerun_v3.sh`.
- Prompts: `prompts/system_prompt.md`, `prompts/*_prompt.md`, `prompts/examples/fsl_examples.json`.
- Outputs: `outputs/v3fix/<run>` (re-runs only). The merged v3 runs are the current results in `outputs/<batch>/<strategy>`, re-scored in full (promoted 2026-11-27 by `scripts/promote_v3.py`); the Results, Anomalies and Pragyan apps show v3. **v2 is archived in `outputs/_archive/2026-11-27_v2/`** (README there).
