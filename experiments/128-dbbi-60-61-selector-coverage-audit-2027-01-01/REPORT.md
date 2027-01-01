# Experiment 128 — 60/61-cell branch coverage audit for the DBBI→FAED selector

Date: 2027-01-01
Pinned source: AppleLamps/combined-puzzle @ c48349a0ccb4fcb363dc79221925e17b9a7a8d08

## Finding

The 83-cell DBBI parse produces 60 ordinary symbols; the complete 84-cell parse produces 61. The two parses share the first 82 logical cells, but the final two source characters differ in ownership. In the 84-cell parse, the final source `e` is logical cell 84, ordinary, value 5. It is not leftover material.

## What prior selector work actually covered

- The FAED row-selector review explicitly says `payload60/2x30`; it tested 32 models, 16 structurally valid, 16 invalid, and 16 distinct outputs.
- The row-selector envelope run was later corrected to 34,272 SalPhaseIon trials (+270 downstream), 135 one-byte padding events, one downstream Terminal pad-valid event, and no key. Its scope inherits the one-based 83-token / 60-value branch.
- The 2026-09-14 payload60 matrixsum report tested 2,098 poster comparison/serialization models, 96 sums of the 60 values and 48 sums of their 25 decoded bytes. It did not test the 61-value branch.
- The 84-cell / 61-value branch was separately tested in `full61_matrices_2026_09_11`: 6×14 and 7×13 matrices, 24 sum lists and 27,512 password trials (103 padding-valid, consistent with chance). This is matrix/sum-list coverage, not a reproduction of the 60-value FAED row-selector construction.
- The 61-value branch's sum is 341; the final ordinary `e` contributes 5. The 60-value branch sum is 336. Treating the final `e` as a leftover is explicitly disproven by source accounting.

## Why this is a real coverage distinction

The old negative result for the 60-value row-selector family cannot be represented as a negative result for every possible 61-value selector. Conversely, the 61-value matrix-sum tests do not automatically cover the missing selector family. The two scopes must remain separate.

## What is not justified yet

No authenticated rule specifies how a 61-value stream should be converted into a row selector, how its final `e=5` should be handled, or how that operation maps into FAED's 2×285 layout. Forcing it into 2×30 plus a remainder, using 5 as an index, or silently dropping the final e would be arbitrary and is not performed here.

## Decision / next work

Do not repeat the 60-value row-selector or 61-value matrix-sum families. The only justified continuation is to recover the exact selector rule from the historical row-selector artifact or an authenticated clue, then apply that same rule without alteration to the complete 61-value parse and compare against its controls. The source repo's retained report lacks the selector script itself, so the operation cannot presently be reproduced from the pinned public files.

No new plaintext, password, private key, or prize-address match was obtained. The puzzle remains unsolved.