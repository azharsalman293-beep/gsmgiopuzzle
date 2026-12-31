# Audit addendum — Experiment 095 execution verified

**Date:** 2026-12-31  
**Source branch:** `codex/experiment-095-matrixsumlist-161-grid-20261231`  
**Source commit:** `bdab54462e83043292133d9745abac846d1e12dc`

## Execution proof

The 095 workflow was found through the commit's pull-request workflow runs:

- Workflow: **Experiment 095 — matrixsumlist 161 grid**
- Run: [52851669872](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/52851669872)
- Job: 163610584434 (`matrixsumlist`)
- Conclusion: **success**
- Checked-out merge commit: `0ddf62b728ef950012f4fdb4a2fb672d9b85d94b`
- Artifact: [18281972364](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/52851669872/artifacts/18281972364)
- Artifact name: `experiment-095-matrixsumlist-report`
- ZIP size: 1,369 bytes
- ZIP SHA-256: `4f6866ba2c1963c5743af11301e694618392329bdffd5bf3b8c4c633f1dcc69c`
- Inner JSON: `p01_matrixsumlist_161_report.json`
- Inner JSON SHA-256: `9cecbd1d276ae3ea78d7e38db8ab1786bc88667f13168aae5a03ef81d7cad784`

The job log explicitly shows the script command, successful output, and artifact upload:
`P01 matrixsumlist-161: tokens=161 matrices=2 top5_total=2721 sum_checks=True`.

## Exact results

The script validates 161 eight-bit tokens, pinned to source transcription SHA-256 `f57865d4211d8541c5e6b9b3fe72831e64d7fa81d57137d928ea39b7baa5d2fc`. Each token has fixed low three bits `110`; its high five bits produce values 1–30.

- Sum of high-five-bit values: **2,721**.
- Sum of full byte values: **22,734**.
- Layout 7×23 row-major: row sums = 402, 361, 408, 377, 445, 370, 358. No prime row sums. Prime column sums occur at positions 1, 9, 11, 13, 17, 18, 21, with values 101, 151, 139, 83, 101, 151, 101.
- Layout 23×7 row-major: column sums = 451, 430, 342, 405, 372, 400, 321. Prime row sums occur at positions 11, 16, 22, with values 109, 137, 97.
- Neither layout produces any row or column sum exactly equal to **479 or 484**.
- Row/column sum conservation passes for both layouts.
- The full-byte sums obey the exact affine relation `byte_sum = 8 × top5_sum + 6 × count` for every row and column.

## Corrected status

The 095 report says `Status: written; CI pending`. That header is stale. The dedicated workflow did run and passed. 095 must be classified as **executed, controls/conservation checks passed, bounded arithmetic census**—not as unverified.

## Interpretation boundary

This test does not prove that 7×23 or 23×7 is the creator's intended orientation. It does not test prime-position zeroing, prime-value zeroing, reinsertion, modular reduction, character decoding, cryptography, or Yin-Yang partitioning. The absence of a 479/484 raw sum in these two layouts closes only these two raw-sum hypotheses. It does not establish that the 161 tokens are irrelevant or that the puzzle is impossible.

No new puzzle-solving experiment was launched during this audit.
