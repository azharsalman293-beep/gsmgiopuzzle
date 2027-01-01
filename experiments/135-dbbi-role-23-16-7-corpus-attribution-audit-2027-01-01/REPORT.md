# Experiment 135 — DBBI role and the 23/16/7 corpus attribution audit
Date: 2027-01-01

## Objective
Continue from Experiments 131–134 by checking whether DBBI actually supplies the payload/corpus for the Architect's 23/16/7 selection instruction, or whether the apparent count match has been over-interpreted.

## Sources
Pinned independent archive:
- Repository: AppleLamps/combined-puzzle
- Commit: c48349a0ccb4fcb363dc79221925e17b9a7a8d08
- GSMG-CLEAN/runs/2026-09-13_b_be_hints/REPORT.md
- GSMG-CLEAN/tools/compare_dbbi_forward_models.py
- gsmg-puzzle-kit/claude/119-current-evidence-ledger.md
- puzle/STATE_OF_PLAY.md
- GSMG-CLEAN/18_CONNECTIONS_AND_REASONING_2026-11-27.md
- GSMG-CLEAN/prior_research_ledgers/read_solve_review/HINT-SYNTHESIS.md
- PUZ message #72215 in messages_2026-09-01_to_2026-10-05.txt (authored by Ugur Keser, not the creator)

This is a source/provenance audit of already committed analysis; no scripts were executed in this turn.

## Findings

### 1. DBBI's 23/16/7 structure is a strong parser/checksum result, not yet a 23-cipher inventory
The 84-logical-cell parser consumes the 91-character DBBI stream under the poster's 25-symbol program:
- 23 prime slots;
- 16 one-character `b` markers and 7 two-character `be` markers;
- 61 ordinary payload positions.

The exact mapping `b -> 2 -> B -> Blue` and `be -> 25 -> Y -> Yellow` is source-motivated by the page's decimal alphabet and creator colour-prime hints. It gives 22/23 correspondence with the first 23 poster colours; marker 21 is the known mismatch and poster colour 24 remains unpaired. The 83-cell alternative gives only 21/23.

The parser's complete consumption and strong marker pattern validate the poster-derived program/DBBI relationship. But the independent source ledger explicitly says DBBI may already be doing the prime-basics work and that it is not established as a separate unfinished instruction. The 23 prime markers are not thereby proven to be 23 cipher algorithms, nor the 16/7 marker classes proven to be 16 encryptions and 7 password objects.

### 2. The 23-cipher / 16-encryption / 7-password line has no authenticated corpus binding
The current evidence ledger records:
- a bounded inventory of 20 encoded fields, six encrypted containers, four explicit plus three inferred gates, and 12 password-component occurrences representing 11 distinct components;
- no full object-ID receipt for that inventory;
- no mapping from the Architect's 23/16/7 counts to a specific corpus or ordering;
- the historic 23-atom list is a chosen test corpus, not an authenticated list or queued task.

Therefore, any experiment that simply takes 23 DBBI prime markers as 23 cipher choices, 16 b markers as 16 encryptions, and 7 be markers as 7 passwords is circular: it reuses the same count match as both evidence and operation.

### 3. Attribution correction
The exact explanation that DBBI is a second copy of the poster's colour sequence/checksum appears in PUZ #72215, authored by Ugur Keser. It is a solver explanation, not a creator statement. It is supported by the parser's measurable 22/23 alignment, but must not be promoted to creator-confirmed intent. The creator-authored evidence supplies the colour-prime pipeline; the checksum interpretation remains an independently supported model.

### 4. Implication for the Phase 3.2 Terminal lock
Experiment 134 correctly distinguishes the outer Phase 3.2 envelope, its decrypted Architect/VIC plaintext, and the inner 96-byte Terminal object. However, the existence of that inner object does not prove that the 23/16/7 sentence is its password recipe. The current evidence ledger says the recipient of "the code you hopefully carry" and the selection operation remain unknown; it also states that nothing after Phase 3.2 is authenticated.

So do not assume that the 23/16/7 instruction maps directly onto the Terminal ciphertext, and do not start another generic password/cipher sweep.

## Decision
The DBBI route should be treated as a structural verifier for the poster program unless a separate source-derived payload operation is found. The next useful work is not a 23×16×7 enumeration. It is to resolve the missing operation at the 479 checkpoint and the meaning of `yinyang`, while keeping the Terminal blob as a distinct possible downstream lock—not as a proven receiver of the 23/16/7 selector.

This also corrects the wording in Experiment 134: "identify the intended Layer-C Terminal key/operation" remains a possible later task, not an authenticated interpretation of the Architect's 23/16/7 sentence.

## Result
No new decryption or private-key candidate was produced. No funded target address matched. This audit prevents a circular DBBI count-based search and narrows the active frontier to a source-supported 479/yinyang operation.
