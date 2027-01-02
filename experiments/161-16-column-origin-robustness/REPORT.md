# Experiment 161 — 16-column origin robustness audit

Date: 2027-01-02

## Question

A recent independent GSMG analysis reports non-random row-order structure in a 256-symbol paired Bifid rail, using a fixed 16-column layout. Because the 16-column origin could itself be a fitted choice, does the signal survive allowing every cyclic origin of the same 16-column grouping?

## Provenance and scope

Input payload and aligned selector were read from the machine-readable `order_report.json` in the public `dqbq/gsmgiopuzzle` experiment 072. That report records primary page SHA-256:

`a83d3de7810f26b19b4965339b76d403e44f6b6877e5d7de2555480ca1779d77`

The present check independently recomputes the row statistic and conditional permutation test from those published 256-symbol arrays. It is a replication/robustness check of the reported arrays, not an independent transcription of the original page bytes.

## Method

- Alphabet: the 23 symbols present in the 256-symbol payload.
- Statistic: Pearson chi-square between 16 position rows and symbol counts.
- Grouping: all 16 cyclic origins, where row membership is determined by `floor(((i + shift) mod 256)/16)`, shift 0..15.
- Null: 100,000 permutations, independently shuffling payload symbols only within their aligned B/C/D/E selector classes. This preserves the selector sequence and each selector class's exact symbol multiset.
- Test statistic for each null sample: the maximum Pearson statistic across all 16 cyclic origins. This accounts for selecting the best cyclic origin within the declared family.
- PRNG: xorshift32, seed 20270102.
- Monte Carlo p: (exceedances+1)/(trials+1).

## Results

Observed Pearson statistics by cyclic origin 0..15:

`414.9998, 418.8601, 407.7538, 389.9878, 392.8967, 389.3685, 387.3993, 361.0901, 360.9377, 368.2872, 378.0904, 368.6955, 403.6357, 402.1724, 413.7553, 420.4288`

- Best cyclic origin: 15
- Maximum observed statistic: 420.4288
- Conditional permutations: 100,000
- Null maxima equal to or above observed: 342
- Family-adjusted Monte Carlo p within the 16-origin family: 0.003430
- Monte Carlo standard error: approximately 0.000185

The fixed origin 0 statistic (414.9998) is reproduced from the published report's value.

## Interpretation and limits

The row-order association survives a scan over all 16 cyclic origins under the selector-preserving null. Thus, the reported structure is not explained merely by choosing one favourable cyclic starting offset.

This is still local structural evidence, not a decoded message or a prize-key derivation. It does not correct for earlier exploration that selected the 16-column representation, the payload/selector construction, or the broader family of possible diagnostics. It also relies on the secondary repository's published arrays; the recorded source hash is provenance metadata, not proof that this audit independently re-extracted those arrays from the primary page.

The next test should identify a positional operation from creator-authenticated instructions and apply it to the original paired source while preserving original offsets. No private key, plaintext, or exact prize-address match was recovered.
