# Experiment 111 — original rabbit image inspection

Date: 2027-01-01  
Status: **SOURCE VISUALLY INSPECTED; HIDDEN-PAYLOAD ROUTE BOUNDED NEGATIVE**  
Puzzle status: **NOT SOLVED**

## Primary artifact

Repository: `AppleLamps/combined-puzzle`  
Commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`  
Path: `puzle/sources/follow_the_white_rabbit.png`  
Git blob SHA: `77e209a501479dfb67b0e72c1fce0628de456ee5`  
PNG IHDR dimensions visible in source bytes: 350 × 350.

The original image was fetched as base64 from the pinned commit and visually inspected, not replaced with an image-search result. It shows a 14×14 colour grid (25×25 px cells) with a rabbit drawing crossing the central cells.

## Existing source-audit facts rechecked

`GSMG-CLEAN/prior_research_ledgers/rabbit_r1/FINDINGS_round1.md`, Addendum 32, records:
- 37 off-colour sub-units in the 70×70 module grid, all black-on-white, bounding box rows 30–42 × columns 32–45; interpreted as the pictorial rabbit (ears, head, body), not a bitstream.
- PNG length 1,958 bytes; chunks IHDR/sRGB/gAMA/pHYs/IDAT/IEND; CRCs valid; no trailing bytes and no tEXt/zTXt/iTXt chunks.
- The #FEFEFE cell at grid coordinate (7,4) is 625 px and falls at spiral index 163; its meaning remains undetermined in the audit.
- The four central surplus cells after the 192-bit payload read `0000` under flat-colour sampling. The former `0100 = 4` claim was withdrawn because it came from a centre-pixel sampling error.

## What this establishes

The obvious hypothesis that the rabbit drawing itself is a hidden 37-bit payload is contradicted by the audited geometry: it is a pictorial overlay. The PNG container also offers no appended or textual payload. This does **not** establish that the picture has no semantic role, nor does it resolve the #FEFEFE anomaly or the creator's “another door” hint.

## Scope limitation

This session visually inspected the original and rechecked the existing pixel/container audit. It did not independently rerun a fresh pixel-by-pixel extraction in this environment. Do not claim a new exhaustive image-channel sweep.

## Branch disposition

Stop treating the 37 rabbit sub-units as a raw bitstream. Preserve the off-white cell and the semantic image clues as unresolved, but move to a different primary artifact rather than expanding arbitrary pixel transforms.

## Handoff

The next unconsumed primary clue is Phase 2's `# X 2 S H 4 Y 0 Q B 15 #` block. A source audit identifies it as an orphan never consumed by the Phase 3 password, and points to a possible relationship with the ten-wide QWERTY/digit-row object and the ten-wide VIC straddling checkerboard. This relation has not been tested. Next step: reconstruct the exact Phase 2 text and its four solved substitutions from source, then test only source-forced alignments between the ten-token block and the VIC board. Do not guess X/Y or scan arbitrary numeric mappings.
