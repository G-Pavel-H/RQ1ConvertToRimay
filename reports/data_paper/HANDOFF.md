# Data paper: handoff

The draft is `rimay_annotation_data_paper.txt`, a LaTeX file in a .txt that Pavel pastes into Overleaf. v1 was commit `e9dee83`. v2 (2026-11-26) re-checked every number against the data and the source PDFs.

## Rules from Pavel

- **Humans are the annotators.** Never present Claude as an annotator. All training, pilot and main annotations are human.
- **No AI-use section (Pavel's decision, 2026-11-26).** The §12 "Use of generative AI" section and the matching threat were removed at Pavel's request. Split units appear only as "drafted during curation and reviewed by the first author". Don't add the section back, and don't write that the first author wrote those units. Risk, flagged to Pavel once: IEEE and Springer require disclosure, and the released `curation.json` provenance field (120 `claude` records, 114 of them split units) shows how the units were made.
- **Source data:** the requests come from the corpus of Pragyan K C et al. (2025), the "Pragyan dataset". "K C" is the surname, so the paper cites it as "K C et al.".
- **Scope (verified 2026-11-26):** the guide never asked for an implied scope. Its worked examples mark scope Missing, and the guide file has one commit (2026-06-02), so it was not changed after the pilot. A1–A3 marked scope Missing in 11 of 12 judgements in training, then Implied in 26 of 30 in the pilot (admin wrote "For all users" in 10 of 10), and Implied in 99 of 150 in main. Curation restored the guide's rule. Implied exists for the actor and the modal verb (guide line 108: a wish gets "must" with modal Implied). The experiment prompts and few-shot examples also use `<MISSING_SCOPE>` (EXPERIMENTS.md line 17).
- **The paper is about the annotation process (NL → Rimay).** Don't use it to reopen gold decisions.
- **Title vs description (Pavel, 2026-11-26):** he disagrees that counting the title would make the incomplete requests complete. The paper only notes, as a process observation, that annotators differed on using the title (#1504) and that the guide was silent on it. No threat, no hypothetical.
- **Atomicity (Pavel, 2026-11-27):** all three annotators agreed on the final 15 non-atomic requests (unanimous); 15 split into 42 units, plus 35 atomic, gives 77. The independent-round stats (κ .60, flags 13/10/19, 20 flagged) stay, labelled as the independent round. The "30 requests" in the agreement section are the 30 nobody flagged, a subset of the 35; always say so.
- **Paska caveats** (paper §6 "Paska validation"; sources: `reports/meeting_2026-11-13/01_anomalies_and_bottlenecks.md` §3.4, `README.md` "Paska integration", `src/parsing_trees.py`, `paska_annotations.json`):
  1. It checks form, not faithfulness (it never sees the NL).
  2. Placeholders are stripped first. 7 incomplete records are left empty (no verdict) and 7 come back as "Incomplete system response", so its rejections just mirror the placeholders.
  3. It has no notion of Implied.
  4. It only merges curly quotes, so an unquoted "and" inside a name is flagged non-atomic.
  5. It hard-codes a list of imprecise verbs (support, define, process, perform, make, get, do).
  6. A trailing "unless" is read as incorrect order.
  7. Its smells come from the financial domain (9 smells, 1,404 requirements).
  8. The parsing step was swapped from allennlp/ELMo (Python 3.8, a .pyc) to Stanza; the jar is unchanged.
  9. It accepted "should" (not a Rimay modal verb).
  - The imprecise-verb list (19 forms, read from `FindSmell.class` in the jar): accomplish, account, come, consid, default, defin, do, done, get, got, gotten, make, perform, process, propos, rais, read, support, want. "have" is not on it.
- **External review fixes (2026-11-27, verified against the PDFs and the data):**
  - K C et al. describe what is missing in free text **by design**. The paper's criticism is now "not tied to a category", not "cannot point to what is missing".
  - Rimay's `then?` is optional.
  - The 2021 grammar allows several actions per response (`RESPONSE_BLOCK_ITEMIZED`); the one-response rule is cited to the Paska paper.
  - Paska is an NLP pipeline plus Rimay-derived patterns, not a grammar parser.
  - The "have because of Paska" claim was removed.
  - Condition type: only 2 of 35 main-study conditions were typed (optional drop-down, default None). Gold: 42 conditions, 29 typed, 13 untyped; atomic 2 of 14 typed.
  - **Pavel (2026-11-27):** condition type was deliberately not a focus, because it has no effect on the verdict. The paper calls it auxiliary, released as recorded and not a gold label. Don't propose curating it.
- **Data fix pending (curation server was running, so not done):** 1283-Signal / Rafo curated text reads "TextSecure should provide themes" → change to "must". It's the only "should" in the 231 records. Its editNote wrongly says "have" is a Paska smell; correct the note too.
- **Aim:** a reference dataset where incompleteness is operational and locatable per slot, so detection and conversion (including by LLMs) can be evaluated on *why*, not only *whether*. Secondary aims: show humans can apply it, and document what the conversion involves. Stated in the Intro "Aim" paragraph; uses listed in the "Intended uses" section.
- **Annotator labels:** A1 = Arthur, A2 = Mko, A3 = Rafo. The first author (account `admin`) took part in training and the pilot only.
- **Commit and push only when asked.**
- **Next step:** refine the paper section by section with Pavel (§0 abstract → §13 refs). v2 already uses the new abstract.

## Where each number comes from (RQ1ConvertToRimay unless noted)

| Claim | Source |
|---|---|
| IAA table, incompleteness .32 / AC1 .72, pairwise .17 / .61 / .23 | `data/curation.json` `originalSlots` (30 `set: atomic`), recomputed; Fleiss also in `data/curated/agreement.json` view `orig30`. AC1 is **not stored anywhere**: recompute it |
| Atomicity κ .60, AC1 .73, flags 13/10/19, 8/6/6 | `data/gold_annotations_main.csv`; flag = checkbox OR `<NON_ATOMIC>` in rimayText OR notes regex (`AnnotationToolForRimay/backend/src/utils/nonAtomic.js`) |
| Cosine median .78 / mean .66, seq .58, 88 pairs | `agreement.json` `orig30.similarity` |
| Pilot table, chrF .56, 40 annotations (1 draft) | `AnnotationToolForRimay/analysis/experiments/exp01_pilot/` README and agreement_report.md |
| Training: 4 requests × 4 annotators | `exp01_pilot/rimay_export_training.csv` |
| Gold table (77 units), 32 with disagreement, 4 incomplete | `data/curated/gold_all_units.csv` |
| Units per request, provenance 9/90/6 and 12/114, reasons 82/41/26/17/11/3 | `data/curation.json` |
| Paska 215 + 14 agree, 2 disagree, 99.1% | `data/curated/paska_annotations.json`, run **2026-11-20** (uncommitted when checked) |
| 47 Signal / 3 Mastodon; 29 of 50 incomplete in source | `curation.json` |
| Source comparison 23/4/4, 46%, κ .13; 6 of 15 non-atomic | `gold_all_units.csv` `pragyanIncomp` |
| K C et al.: quote, κ .65/.40/.87, batches 20/50/30, 57 of 100, stratified by status, 2 annotators | `Resources/VeizagaNdCyVeizagaPaska/2025_Pragyan_DemystifyingFeatureRequests.pdf` (arXiv 2507.13555) |
| Empty spans ("N/A") in all 57 incompleteness annotations, no sub-type | `data/pragyan/100-FeatureRequests-Corpus-Reconciled.csv` |
| Rimay: 2,755 requirements, 11 SRSs; If/When/While/Where/Before-After; must/shall/will | `Resources/.../2020_Veizaga_Rimay.pdf` |
| Paska: nine smells | `Resources/.../2023_Veizaga_Automated_Smell_Detection_in_NL_Requirements.pdf` |
| Guide ≈2,000 words, ten patterns, "primary action only" rule, condition types | `AnnotationToolForRimay/frontend/src/assets/annotation_guide.md` (1,991 words; line 98) |

## Fixed in v2

1. **Paska numbers:** v1 said 213 + 4 disagreements (98.3%), from the 2026-10-07 run. Updated to 2 disagreements, 99.1%.
2. **Corpus authors:** the surname is **K C**; "Pragyan" is the first name. The cite key is now `kc2025` and the text says "K C et al."
3. **Spans:** v1 said "no span". The corpus does have a span field, but every incompleteness annotation's span is empty ("N/A"). Reworded.
4. **Incomplete examples:** the wording is now "the description gives no action". A neutral "Title versus description" process note was added.
5. **Rimay background:** "ten patterns" comes from our guide, not the Rimay paper. Condition keywords now follow the grammar.
6. **Table 1:** v1 used invented examples. Now it uses real units #4031, #222/2 and #496.
7. **AI-use section removed** at Pavel's request (see Rules).
8. **Pilot gaps (i)–(iii) dropped:** the guide was never revised. The scope story is now the "habit that appeared in the pilot" described in Rules.
9. **References:** added Zowghi & Gervasi 2003 (taken from K C et al.'s own reference list). Rimay and Paska volume and pages are marked TODO.

## Still open (assumptions not verified)

- How the 64 requests were selected (random or stratified?).
- The annotators' background, compensation, consent, and whether their names may be released.
- Whether training had a joint discussion session.
- Where "For all users" came from in the pilot (the training discussion?). Pavel doesn't remember asking for it.
- When the pattern-number field was dropped from the instructions.
- Whether disputed cases were discussed with the annotators during curation.
- The release files must rename provenance `claude` → `curation-drafted` and reason `opus` → `misstatement` (the paper already uses the new names).
- Mojibake in source texts (e.g. #1504 "üôà").
- Rimay EMSE article number, Paska TSE volume and pages, K C et al.'s published venue, the MiniLM reference, and an incompleteness-survey reference.
- The ethics, licence, DOI and funding TODOs.
- Venue choice and whether annotators are co-authors.
