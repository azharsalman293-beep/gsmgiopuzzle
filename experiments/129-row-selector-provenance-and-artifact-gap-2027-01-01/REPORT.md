# Experiment 129 — Row Selector provenance and missing-artifact audit
Date: 2027-01-01

## Purpose
Resolve whether the original 32-model FAED Row Selector report and the later 34,272 AES follow-up are contradictory, and determine whether the original implementation/results are recoverable from the canonical public research repositories.

## Verified findings

1. The original report is `prior_research_ledgers/puz_op/FAED_ROW_SELECTOR_REPORT.md`, blob `4eb00b99c322ffd4cab5055d4025dd2c6a2a1eba`, in `AppleLamps/GSMG-CLEAN` at commit `37dafec154438d6e73bb11e105e1f836d68bba03`. It is also present in the pinned `AppleLamps/combined-puzzle` snapshot `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`.

2. That report says the command was `python rabbit/analysis/faed_row_selector_review_2026_09_10.py`; it tested 32 models (16 structurally valid, 16 out of range), produced 16 distinct outputs, and explicitly says no AES trials or verified plaintexts. It also says the width-30 models use a 19-row FAED matrix and produce 30 symbols; width-15 cases use adjacent pairs and reject out-of-range sums without modular wrapping. It refers to a `results.json` containing full selections, offsets and numeric conversions.

3. Later canonical review files `03_OPEN_LEADS.md` and `06_SESSION_LOG_REVIEW.md` explicitly record a subsequent FAED row-selector AES follow-up on 2026-09-10: 34,272 SalPhaseIon trials, 135 pad-1 hits, 270 downstream trials, one Terminal pad-valid, no key. They point to the external Windows path:
`E:\\rabbit-combined\\rabbitv3\\rabbit\\analysis\\out\\faed_row_selector_aes_2026_09_10\\REPORT.md`.
This resolves the apparent contradiction: the first report describes the selector-construction stage; the later records describe a separate AES follow-up stage.

4. A complete recursive tree audit of `AppleLamps/GSMG-CLEAN` at the cited commit (1,502 entries, not truncated) and `AppleLamps/combined-puzzle` at the pinned commit (5,508 entries, not truncated) found no copy of the selector Python script, its `results.json`, or the AES follow-up report. The only path matching row-selector/FAED-selector/AES naming in either tree is the original Markdown report.

5. Gmail search located the user's Experiment 128 email, which correctly records that 34,272 trials belong to the 60-value/83-cell DBBI branch. Gmail returned HTTP 429 when attempting to open the original ZIP and older attachment threads in this turn; no claim is made that the attachment was re-inspected now.

## Conclusions
- The original 32-model construction stage and the later AES follow-up are sequential, not contradictory.
- The full implementation, exact 16 model strings/selections and AES follow-up details cannot be independently reproduced from the canonical public trees currently available.
- The 61-value DBBI parse has not been shown to have been tested with the exact same row-selector construction. It must not be labelled tested or untested until the original script/recipe is recovered; mechanically adapting the 60-value rule without its exact source would be speculative.
- No new key candidate was derived and no prize-address match was found in this audit.

## Next actionable requirement
Recover the original external workspace artifacts named above, especially:
- `rabbit/analysis/faed_row_selector_review_2026_09_10.py`
- its `results.json`
- `analysis/out/faed_row_selector_aes_2026_09_10/REPORT.md`
- associated logs / input manifests

The previously inspected `gsmgiopuzzle-main.zip` did not contain these named artifacts. Do not rerun the 34,272 AES trials absent a demonstrated coverage gap or recovered recipe.
