# v3 targeted re-runs: exactly which requirements

Only requirements hit by a **setup** anomaly (file `reports/meeting_2026-11-13/01_anomalies_and_bottlenecks.md` §3) are re-run. Model shortfalls (unit counts, text outside the block) are not re-run.

Why a requirement is re-run:
- **refusal**: the reply was a safety-classifier interruption (§3.1).
- **implied**: the model wrote `<MISSING_ACTOR>` or `<MISSING_MODAL_VERB>` where the gold says the actor or modal verb is implied or present (§3.3).
- **fsl-missed**: a few-shot run missed a gold-incomplete requirement (§3.2).
- **control**: one of the 4 gold-incomplete requirements (83, 1504, 592, 496), re-run in every Exp 1 and Exp 3 run that is re-run, so that hits are also measured with the new prompt.

Paska's quote fix (§3.4) needs no LLM call: every kept unit with straight quotes is re-checked by Paska (`scripts/merge_v3.py`).

Not re-run (no setup anomaly): `exp2_units_haiku/fsl`, `exp2_units_haiku/cot`, `exp2_units_sonnet/fsl`, `exp2_units_opus/fsl`.

| Run | Calls | Refusal | Implied | FSL-missed | Controls |
|---|---|---|---|---|---|
| `exp1_atomic_haiku/zsl` | 5 | — | 2 | — | 1504, 496, 83 |
| `exp1_atomic_haiku/fsl` | 4 | — | 0 | 1504, 496, 592, 83 | — |
| `exp1_atomic_haiku/cot` | 7 | — | 5 | — | 496, 83 |
| `exp1_atomic_sonnet/zsl` | 15 | — | 13 | — | 496, 83 |
| `exp1_atomic_sonnet/fsl` | 4 | — | 0 | 1504, 496, 592 | 83 |
| `exp1_atomic_sonnet/cot` | 19 | — | 17 | — | 496, 83 |
| `exp1_atomic_opus/zsl` | 21 | — | 20 | — | 83 |
| `exp1_atomic_opus/fsl` | 4 | — | 0 | 1504, 496, 592, 83 | — |
| `exp1_atomic_opus/cot` | 34 | 107-Mastodon | 32 | — | 83 |
| `exp2_units_haiku/zsl` | 4 | — | 4 | — | — |
| `exp2_units_sonnet/zsl` | 5 | — | 5 | — | — |
| `exp2_units_sonnet/cot` | 6 | — | 6 | — | — |
| `exp2_units_opus/zsl` | 7 | — | 7 | — | — |
| `exp2_units_opus/cot` | 13 | — | 13 | — | — |
| `exp3_blind_haiku/zsl` | 15 | — | 14 | — | 83 |
| `exp3_blind_haiku/fsl` | 5 | — | 1 | 1504, 496, 592 | 83 |
| `exp3_blind_haiku/cot` | 14 | — | 12 | — | 496, 83 |
| `exp3_blind_sonnet/zsl` | 38 | — | 37 | — | 83 |
| `exp3_blind_sonnet/fsl` | 4 | — | 0 | 1504, 496, 592 | 83 |
| `exp3_blind_sonnet/cot` | 35 | — | 34 | — | 83 |
| `exp3_blind_opus/zsl` | 37 | — | 36 | — | 83 |
| `exp3_blind_opus/fsl` | 6 | — | 2 | 1504, 496, 592, 83 | — |
| `exp3_blind_opus/cot` | 47 | 6459-Signal, 7310-Signal | 44 | — | 83 |
| **Total** | **349** | | | | |

## Requirement IDs per run

- `exp1_atomic_haiku/zsl` (5): 1363-Signal, 1504-Signal, 496-Signal, 592-Signal, 83-Signal
- `exp1_atomic_haiku/fsl` (4): 1504-Signal, 496-Signal, 592-Signal, 83-Signal
- `exp1_atomic_haiku/cot` (7): 1363-Signal, 1504-Signal, 2943-Signal, 4333-Signal, 496-Signal, 592-Signal, 83-Signal
- `exp1_atomic_sonnet/zsl` (15): 107-Mastodon, 1504-Signal, 1761-Signal, 2055-Signal, 2943-Signal, 4230-Signal, 4245-Signal, 4333-Signal, 496-Signal, 592-Signal, 6031-Signal, 8-Mastodon, 801-Signal, 828-Signal, 83-Signal
- `exp1_atomic_sonnet/fsl` (4): 1504-Signal, 496-Signal, 592-Signal, 83-Signal
- `exp1_atomic_sonnet/cot` (19): 1283-Signal, 1504-Signal, 175-Signal, 2055-Signal, 245-Signal, 2943-Signal, 4031-Signal, 42-Mastodon, 4230-Signal, 4333-Signal, 496-Signal, 5555-Signal, 592-Signal, 6031-Signal, 695-Signal, 757-Signal, 8-Mastodon, 83-Signal, 937-Signal
- `exp1_atomic_opus/zsl` (21): 107-Mastodon, 1363-Signal, 1504-Signal, 175-Signal, 1761-Signal, 2055-Signal, 245-Signal, 2943-Signal, 4031-Signal, 4230-Signal, 4333-Signal, 496-Signal, 5555-Signal, 592-Signal, 695-Signal, 757-Signal, 8-Mastodon, 801-Signal, 828-Signal, 83-Signal, 937-Signal
- `exp1_atomic_opus/fsl` (4): 1504-Signal, 496-Signal, 592-Signal, 83-Signal
- `exp1_atomic_opus/cot` (34): 107-Mastodon, 1283-Signal, 1363-Signal, 1504-Signal, 175-Signal, 1761-Signal, 2055-Signal, 245-Signal, 2943-Signal, 316-Signal, 4031-Signal, 42-Mastodon, 4230-Signal, 4245-Signal, 4333-Signal, 455-Signal, 496-Signal, 5529-Signal, 5555-Signal, 5775-Signal, 592-Signal, 6031-Signal, 6069-Signal, 6077-Signal, 6459-Signal, 695-Signal, 7310-Signal, 7345-Signal, 757-Signal, 8-Mastodon, 801-Signal, 828-Signal, 83-Signal, 937-Signal
- `exp2_units_haiku/zsl` (4): 1065-Signal, 222-Signal, 7567-Signal, 802-Signal
- `exp2_units_sonnet/zsl` (5): 1055-Signal, 4821-Signal, 5904-Signal, 6111-Signal, 802-Signal
- `exp2_units_sonnet/cot` (6): 1055-Signal, 222-Signal, 5904-Signal, 6111-Signal, 7567-Signal, 802-Signal
- `exp2_units_opus/zsl` (7): 1055-Signal, 1065-Signal, 1692-Signal, 222-Signal, 226-Signal, 4821-Signal, 6111-Signal
- `exp2_units_opus/cot` (13): 1055-Signal, 1065-Signal, 1692-Signal, 222-Signal, 226-Signal, 328-Signal, 4821-Signal, 5904-Signal, 6111-Signal, 6362-Signal, 6390-Signal, 7567-Signal, 802-Signal
- `exp3_blind_haiku/zsl` (15): 1363-Signal, 1504-Signal, 175-Signal, 222-Signal, 2943-Signal, 4031-Signal, 42-Mastodon, 4333-Signal, 496-Signal, 592-Signal, 6362-Signal, 6390-Signal, 828-Signal, 83-Signal, 937-Signal
- `exp3_blind_haiku/fsl` (5): 1504-Signal, 222-Signal, 496-Signal, 592-Signal, 83-Signal
- `exp3_blind_haiku/cot` (14): 1363-Signal, 1504-Signal, 222-Signal, 226-Signal, 2943-Signal, 4031-Signal, 42-Mastodon, 4333-Signal, 4821-Signal, 496-Signal, 592-Signal, 6390-Signal, 6424-Signal, 83-Signal
- `exp3_blind_sonnet/zsl` (38): 1055-Signal, 1065-Signal, 107-Mastodon, 1283-Signal, 1363-Signal, 1504-Signal, 1692-Signal, 1761-Signal, 2055-Signal, 222-Signal, 245-Signal, 2943-Signal, 316-Signal, 4031-Signal, 42-Mastodon, 4230-Signal, 4333-Signal, 496-Signal, 5555-Signal, 5775-Signal, 5904-Signal, 592-Signal, 6031-Signal, 6111-Signal, 6362-Signal, 6390-Signal, 6424-Signal, 6459-Signal, 695-Signal, 7310-Signal, 7345-Signal, 7567-Signal, 757-Signal, 8-Mastodon, 802-Signal, 828-Signal, 83-Signal, 937-Signal
- `exp3_blind_sonnet/fsl` (4): 1504-Signal, 496-Signal, 592-Signal, 83-Signal
- `exp3_blind_sonnet/cot` (35): 1055-Signal, 107-Mastodon, 1283-Signal, 1363-Signal, 1504-Signal, 175-Signal, 2055-Signal, 222-Signal, 226-Signal, 245-Signal, 2943-Signal, 316-Signal, 42-Mastodon, 4230-Signal, 4245-Signal, 4333-Signal, 455-Signal, 496-Signal, 5529-Signal, 5555-Signal, 5775-Signal, 592-Signal, 6069-Signal, 6111-Signal, 6362-Signal, 6390-Signal, 7310-Signal, 7345-Signal, 7567-Signal, 757-Signal, 8-Mastodon, 801-Signal, 802-Signal, 828-Signal, 83-Signal
- `exp3_blind_opus/zsl` (37): 1055-Signal, 1065-Signal, 107-Mastodon, 1363-Signal, 1504-Signal, 1692-Signal, 175-Signal, 1761-Signal, 2055-Signal, 222-Signal, 2943-Signal, 328-Signal, 4031-Signal, 4230-Signal, 4245-Signal, 4333-Signal, 455-Signal, 4821-Signal, 496-Signal, 5555-Signal, 5775-Signal, 5904-Signal, 592-Signal, 6031-Signal, 6069-Signal, 6111-Signal, 6362-Signal, 6390-Signal, 6459-Signal, 695-Signal, 7345-Signal, 757-Signal, 8-Mastodon, 801-Signal, 802-Signal, 828-Signal, 83-Signal
- `exp3_blind_opus/fsl` (6): 1504-Signal, 496-Signal, 592-Signal, 6390-Signal, 802-Signal, 83-Signal
- `exp3_blind_opus/cot` (47): 1055-Signal, 1065-Signal, 107-Mastodon, 1283-Signal, 1363-Signal, 1504-Signal, 1692-Signal, 175-Signal, 1761-Signal, 2055-Signal, 222-Signal, 226-Signal, 245-Signal, 2943-Signal, 316-Signal, 328-Signal, 4031-Signal, 42-Mastodon, 4230-Signal, 4245-Signal, 4333-Signal, 455-Signal, 4821-Signal, 496-Signal, 5529-Signal, 5555-Signal, 5775-Signal, 5904-Signal, 592-Signal, 6031-Signal, 6069-Signal, 6111-Signal, 6362-Signal, 6390-Signal, 6457-Signal, 6459-Signal, 695-Signal, 7310-Signal, 7345-Signal, 7567-Signal, 757-Signal, 8-Mastodon, 801-Signal, 802-Signal, 828-Signal, 83-Signal, 937-Signal

49 distinct requirements are re-run in at least one run.
