# Experiment 095 — dated status correction (2026-12-31)

The original `REPORT.md` header says “written; CI pending”. This status is stale and superseded by the following verified run:

- GitHub Actions PR run: 52851669872
- Job: 163610584434 (`matrixsumlist`)
- Conclusion: success
- Artifact: 18281972364 (`experiment-095-matrixsumlist-report`)
- ZIP SHA-256: `4f6866ba2c1963c5743af11301e694618392329bdffd5bf3b8c4c633f1dcc69c`

The job log confirms the script ran and printed:
`P01 matrixsumlist-161: tokens=161 matrices=2 top5_total=2721 sum_checks=True`.

The machine-readable output confirms both 7×23 and 23×7 raw row-major layouts, sum conservation, and byte-sum affine checks. Neither layout yields a row or column sum equal to 479 or 484. The test does not cover zeroing, reinsertion, modulo, decoding, cryptography, or Yin-Yang operations.

**Correct status:** EXECUTED — bounded arithmetic hypothesis census; workflow and artifact verified. This is not a solution and does not prove either layout was creator-intended.
