# Experiment 101 — report

<badge color="success">Reproduction and controls passed</badge> Focused run 52855791281.

## Text and matrix mapping

Transcript source: Scott Manning's Architect transcript. The seven content words immediately before "There are two doors" are:
`anomaly revealed as both beginning and end`.
The five-word suffix is `as both beginning and end`.

The 7×5 selector matrix after zeroing invalid-x positions gives row sums `1,6,6,7,7,3,4` and column sums `6,11,7,3,7`.
- Row one-based direct selection: `anomaly, and, and, end, end, as, both`.
- Row zero-based modulo-7 control: `revealed, end, end, anomaly, anomaly, both, beginning`.
- Column modulo-5 selection: `as, as, both, beginning, both`.

For each selected word, Yin-Yang means first and last letter. Individual words/pairs and direct grouped/interleaved/reversed combinations were tested.

## Decryption result

- 58 distinct candidate password strings.
- Seven fixed blobs and three established crypto forms.
- 1,218 declared combinations; 580 applicable attempts; 638 skips.
- C04 positive/negative controls and oracle self-check passed.
- Zero plaintext-gate passes, zero 32-byte scalar checks, zero target-address hits.

This closes only the tested 7×5 row/column index and first/last-letter password readings. It does not prove that the phrase `lastwordsbeforearchichoice` has no further role.
