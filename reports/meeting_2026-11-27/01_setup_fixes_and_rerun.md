# Setup anomalies fixed and re-run: what changed (2026-11-27)

Follows up on last meeting's anomaly file (`reports/meeting_2026-11-13/01_anomalies_and_bottlenecks.md` §3–4): re-run only the anomalies that our setup caused.

## What was done
1. **Four setup fixes:**
   - refusals are detected and retried
   - "implied" is defined in the prompt (the guide's Present / Implied / Missing)
   - one few-shot example now shows a missing action (the guide's worked example 2)
   - Paska gets curly quotes
2. **Re-ran only the affected requirements:** 349 of 2,700 calls, in 23 of 27 runs. These are:
   - the 3 refusals
   - each run's implied over-flags
   - few-shot misses of the 4 gold-incomplete requirements
   - those 4 as controls

   Exact list: `reports/v3_rerun/RERUN_LIST.md`.
3. **Merged** the new answers into each run; the other 2,351 answers are kept.
4. **Re-scored all 27 runs in full**, because the re-run answers change every overall score.
5. **v3 is now the current result set.** v2 is archived in `outputs/_archive/2026-11-27_v2/`.

## Headline
- **False alarms: 411 → 31** (all runs).
- **Real detection unchanged:** v2 had 45 hits on the 4 gold-incomplete requirements, but only 21 flagged the action, the slot that is actually missing; the rest came from flagging the actor or modal verb on everything. v3 has 22 hits, all for the right reason.
- **Still missed:** #592 and #496, because the models take the action from the title ("support emoji", "change the maximum size of MMS").

## Rimay Results (dashboard)
Exp 3, verdict agreement and Paska pass (v2 → v3):

| Run | Verdict agreement | Paska pass |
|---|---|---|
| Opus CoT | 19% → 91% | 18% → 68% |
| Sonnet zero-shot | 30% → 94% | 27% → 91% |
| Opus zero-shot | 32% → 88% | 30% → 88% |
| Sonnet CoT | 44% → 92% | 41% → 91% |
| Haiku zero-shot | 83% → 87% | 80% → 79% |

False alarms on the 73 complete units in Exp 3:

| Run | v2 | v3 |
|---|---|---|
| Sonnet zero-shot | 54 | 2 |
| Sonnet CoT | 43 | 3 |
| Opus zero-shot | 52 | 5 |
| Opus CoT | 62 | 4 |

- Cosine to the annotators rises for every Sonnet and Opus zero-shot and CoT run (e.g. Exp 1 Opus CoT .66 → .77). Few-shot is unchanged.
- Exp 1 and Exp 2: every run now has 0 false alarms.

## Rimay Anomalies (Exp 3)
- The 201 re-run replies carry a **"re-run (v3)"** tag.
- The 2 refusals (6459, 7310) are now normal conversions.

## Rimay Pragyan
LLM verdicts on the 35 atomic requests:

| Run | Flagged incomplete | κ vs Pragyan |
|---|---|---|
| Opus zero-shot | 21 → 1 | .39 → .03 |
| Opus CoT | 33 → 0 | −.11 → .00 |
| Sonnet zero-shot | 14 → 2 | .30 → .06 |

- **This removes last meeting's claim** that "LLMs that judge freely behave like Pragyan's annotators". That resemblance came from the over-flagging bug. Once implied is defined, no model looks like Pragyan.

## Anomalies left (all runs, v2 → v3)

Model shortfalls, not re-run by design:

| Anomaly | v2 | v3 |
|---|---|---|
| Wrong unit count (Exp 3) | 45 | 45 |
| Atomic requirement split | 42 | 40 |
| Non-atomic requirement merged | 10 | 11 |
| Text outside the answer block | 90 | 78 |
| `<NON_ATOMIC>` added to an atomic requirement | 9 | 7 |
| No answer block (refusals) | 3 | 0 |

Setup side:

| | v2 | v3 |
|---|---|---|
| Implied over-flags (actor / modal verb marked missing) | 698 | 59 |
| False alarms | 411 | 31 |

## Caveats to raise
- **Targeted, not full.** Few-shot answers that were not re-run come from the old examples. Only a full few-shot re-run (255 calls) would show whether the new missing-action example adds false alarms elsewhere.
- The subscription backend can't set temperature, so re-runs carry run-to-run noise.
- Haiku is still 4.5, against Sonnet and Opus 5.5.
- The batch verdict summaries in the Results app exist only for v2 (9 Opus calls to regenerate).

## Questions for the meeting
1. Should the title count as part of the requirement? It decides #592 and #496.
2. Run the full few-shot re-run (255 calls)?
3. Add Haiku 5.5 to remove the generation confound?

Full per-run table: `reports/v3_rerun/RESULTS.md`.
