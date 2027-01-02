# Experiment 160 — DBBI periodicity audit

Date: 2027-01-02

## Question

The 91-symbol DBBI segment has a high raw index of coincidence (IC ≈ 0.1509), and an independent audit reports a strongly skewed symbol distribution. Does that skew indicate a simple repeating key/period structure that could constrain a cipher family?

## Exact input

`DBBIBFBHCCBEGBIHABEBEIHBEGGEGEBEBBGEHHEBHHFBABFDHBEFFCDBBFCCCGBFBEEGGECBEDCIBFBFFGIGBEEEABE`

Length 91; alphabet A–I.

Frequency counts:
- B: 25
- E: 18
- F: 10
- G: 10
- C: 8
- H: 8
- I: 5
- D: 4
- A: 3

Raw IC = 0.1509157509.

## Test

For each candidate period p = 2..30, split the stream into p residue classes (positions i mod p) and calculate the mean within-class IC. This is a simple periodicity diagnostic, not a cipher solver.

Null model: 20,000 random permutations of the exact same 91 symbols, preserving the complete symbol-frequency histogram. Fixed PRNG seed 123. For each permutation, compute the maximum mean within-class IC across all 29 candidate periods. This controls the period-selection effect within the declared range.

## Results

- Period 13 (a natural factor of 91): mean within-class IC 0.201465. Its uncorrected, fixed-period permutation p-value is approximately 0.0160.
- Period 26: mean within-class IC 0.224359, the largest value among periods 2..30.
- But after comparing the observed maximum against the maximum across all 29 periods in each shuffled stream, 3,909 of 20,000 permutations equal or exceed the observed maximum: family-wise Monte Carlo p ≈ 0.1955.
- Period 7, the other factor of 91: mean within-class IC 0.155678; uncorrected p ≈ 0.3572.

## Interpretation

The stream is strongly frequency-skewed overall, but this diagnostic does **not** establish a repeating period. The apparently interesting period-13 value loses force when the period is selected from a range; the maximum-period statistic is compatible with the fixed-frequency shuffle null (p ≈ 0.20).

This does not rule out transposition, a non-periodic substitution, a position-dependent mapping, or another keyed operation. It only says that a simple repeating-period explanation is not supported by this test.

## Consequence for the puzzle

Do not infer a 13-character key or a 7×13 tableau merely because 91 = 7×13. The next useful DBBI work needs an operation specified by a primary clue, rather than another period inferred from the length or from the observed frequencies.

No AES plaintext, private key, or prize-address match was recovered.
