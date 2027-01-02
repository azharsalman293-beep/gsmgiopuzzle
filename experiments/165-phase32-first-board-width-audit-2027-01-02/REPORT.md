# Experiment 165 — Phase 3.2 “first board” width audit

Date: 2027-01-02
Branch: codex/experiment-110-screen-line-stop-20270101

## Question
What is the width of the “first one seen” board referenced by the Phase 3.2 Architect line: “... on a sad board but as wide as the first one seen.”

## Primary asset inspected
`raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png`

The image contains the original GSMG.IO 5 BTC poster. The upper puzzle graphic is a square grid. Counting its visible cell boundaries gives **14 columns × 14 rows**. The poster's title, QR code, and address below the red separator are not part of the grid.

## Disambiguation
`raw/github/Naddiseo-gsmgio-5btc-puzzle/working/phase2-assets/chess.png` contains a separate chess position with an **8 × 8** chessboard. It is a later, distinct asset and should not replace the first poster grid as the referent unless additional source evidence says otherwise.

The Google screenshots `google-3.1.1.png` and `google-3.1.3.png` are search-result screenshots, not board images. The Phase 3.2 screenshot is a text-editor view of the clue file, not a board.

## Result
- Observed first poster grid width: **14 cells**.
- Observed first poster grid height: **14 cells**.
- Candidate dimensional constraint for the later “sad board”: **14 columns**.
- This is a source-image measurement, not yet a cipher solution.

## What remains unresolved
The words “sad board,” “fubcd-king,” “oracle-queen,” “thingky mvps,” and “One for one, four for one” remain uninterpreted. Do not silently normalize spelling or assume chess.
No mapping from these phrases to a 14-column data structure has been established. No AES plaintext or private key was recovered by this observation.

## Next bounded test
Search the Phase 3.2 source/notebook and adjacent original assets for an explicit board-like data structure whose width is 14. Only test 14-column interpretations that preserve source order and explain both “one for one” and “four for one”; avoid arbitrary matrix reshaping.
