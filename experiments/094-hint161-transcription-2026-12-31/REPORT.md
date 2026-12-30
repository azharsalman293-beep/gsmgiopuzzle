# Experiment 094 — report

Status: source transcription recovered; focused CI run 52851325245 passed. Puzzle NOT SOLVED.

## Verified transcription

- Source: `raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2023-02-23.png`
- Source SHA-256: `5dddf73995c45497facb034e3d38d2bbbe3642603b15fce22e118d34209c0197`
- Dimensions: 551×760.
- Tesseract PSM 4 and PSM 11 independently segmented the same 161 eight-bit tokens with exact sequence agreement.
- Concatenated-token SHA-256: `f57865d4211d8541c5e6b9b3fe72831e64d7fa81d57137d928ea39b7baa5d2fc`.
- All 161 tokens are binary bytes and every token ends in `110`.
- PSM 3 returned 160 tokens because of a segmentation omission; it is retained as a diagnostic, not used to alter the consensus.

The exact token sequence is stored in `results/p01_hint161_transcription_summary.json`.

## Exact creator-message recovery

Converting the 161 tokens to bytes, reversing the eight bits within each byte, then reversing the order of the bytes yields the exact message:

`yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised`

The decoded byte SHA-256 is `ca3d8ab58d893c9a3b955adbdb4f6bf812dd86941401f2d583729e1c1e16c5f5`, matching the historical validated fingerprint in Discovery #62.

## Interpretation boundary

The 161 values are transport-encoded message bytes, not an independent numeric operand. The 7×23 count is an arithmetic factorization of the message length; it does not authorize treating the message bytes as a numeric matrix or deriving keys from row/column sums. The clue sequence is recovered exactly; its operations remain to be resolved in creator order.
