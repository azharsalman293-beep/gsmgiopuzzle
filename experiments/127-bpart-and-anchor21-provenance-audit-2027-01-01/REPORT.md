# Experiment 127 — BPART provenance and the anomalous-21 lead audit

Date: 2027-01-01
Pinned evidence: AppleLamps/combined-puzzle @ c48349a0ccb4fcb363dc79221925e17b9a7a8d08

## Question

Can the community claim that DBBI plus "prime basics" yields a selector with an anomalous anchor at 21 and the English output `BPART` be reproduced as a deterministic, source-grounded operation on DBBI and FAED?

## Primary-source transcript findings

The archived community transcript records:

- #71986: Doober says DBBI plus prime basics gives a selector with an anomalous anchor at 21; overlaying it with FAED's two 285-character rows might produce coordinates, but they did not point to anything (or might not be coordinates).
- #72214: Doober says that in "a certain mathematical configuration" DBBI supplies `BPART`.
- #72349–#72350: DBBI is treated as the source and prime basics inserted; the result is called a selector, but the author says it is hard to determine how it selects or produces.
- #72351–#72352: `BPART` is reported as one English product; the author explicitly says they do not know whether it means "B part", "half and better half", or "better part".
- #72354: the author speculates that DBBI/FAED may be the "source codes" and refers to 23, 16 and 7 with prime basics. This is the author's theory, not creator confirmation.

No recipe, index sequence, row/column convention, or transformation producing `BPART` is supplied in these messages. The word therefore cannot be treated as a verified output or a key component.

## What anchor 21 actually refers to

The established DBBI grammar inserts the poster's off-white `#FEFEFE` cell into the 24-marker colour sequence at spiral position 164, making it the 21st symbol of the 25-symbol colour program. The resulting program is used in the prime-position parse of DBBI. This is already a known, reproduced structural fact; it is not an independently derived coordinate from FAED.

## Prior tests located — do not repeat

1. `GSMG-CLEAN/runs/2026-09-15_faed_anchor_dbbi/REPORT.md`:
   - FAED anchors 5, 479, 484 applied to DBBI prime logical cells.
   - Both 83-cell and 84-cell DBBI parses.
   - DBBI-token and poster-colour schedules; zero/one-based indexing; circular FAED windows radius 0–12; forward/reverse windows; replace/add/subtract/reverse-subtract/XOR.
   - 1,040 candidates, 940 distinct logical-cell streams.
   - No exact known instruction, no readable/unique output; best Bifid score below randomized-control maximum.
   - Explicitly leaves open length/traversal changes and positions inside ordinary payload.
2. `GSMG-CLEAN/runs/2026-09-15_dbbi_framing_architect/REPORT.md`:
   - 83 logical cells, 23 prime boundaries, 24 gaps, 60 ordinary cells.
   - 518 candidates for gap/terminal indexing and interval reversals against Architect edit tables.
   - Zero exact Architect-differential matches and zero known-instruction hits.
3. `GSMG-CLEAN/prior_research_ledgers/puz_op/FAED_ROW_SELECTOR_REPORT.md`:
   - 32 FAED row-selector models (16 structurally valid), 16 distinct outputs.
   - No verified plaintext or AES trials.
4. `puzle/gsmgio-5btc-puzzle-master/prime_basics_source_reinsert_audit.json`:
   - 6,912 candidate records, 2,562 unique valid scalars, no exact target match.
   - Its scope is Architect source layers and named anchors, not Bitcoin Core source or HTML source.

## Conclusion

The public evidence supports:
- DBBI's prime/color parse as a structural encoding of the poster program;
- the off-white cell's position as program symbol 21;
- a separate community hypothesis that some further DBBI/FAED selector may exist.

It does **not** support a reproducible derivation of `BPART`, a coordinate map, or a private-key candidate. The 21st-symbol fact and the reported `BPART` word must remain separate until a complete recipe connects them.

## Next defensible boundary

Do not repeat prime-cell replacement, anchor-window arithmetic, gap indexing, or the already tested 2×30/row-selector variants. The remaining meaningful question is whether the creator's "source codes" means a source representation outside the Architect plaintext (e.g. actual published source-code artifacts), followed by the specified reinsertion and 23-cipher/16-encryption/7-password selection stage. That branch is not validated by the community's `BPART` claim and needs its own creator-grounded operation before any candidate generation.

No private key derived. No prize-address match.