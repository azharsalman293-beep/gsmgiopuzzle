# Experiment 102 — report

<badge color="success">Reproduction and controls passed</badge> Focused run 52856805221.

## Matrix and text alignment

- Canonical 14×14 image SHA-256: `38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830`.
- Blue-prime5 zeroing leaves 23 active markers; blue and yellow prime totals both equal 479.
- Row sums: `24,68,53,71,96,156,106,31,90,114,61,43,42,3`.
- Column sums: `2,36,81,59,71,96,162,114,43,102,98,47,29,18`.
- Opposite-end row pair sums: `27,110,96,132,210,246,137`.
- Opposite-end column pair sums: `20,65,128,157,173,139,276`.
- Architect's last 14 words: `fundamental flaw is ultimately expressed and the anomaly revealed as both beginning and end`.

## Decryption result

- Tested both direct row/column sums and opposite-end pair sums as modulo-14 indices (one-based primary, zero-based control), followed by Yin-Yang first/last-letter readings.
- 120 distinct candidate password strings; seven fixed blobs; three established crypto forms.
- 2,520 declared combinations; 1,200 applicable attempts; 1,320 skips.
- C04 positive/negative controls and oracle self-check passed.
- Zero plaintext-gate passes, zero 32-byte scalar checks, zero target-address hits.

This closes only these direct 14×14 sum-index / last-14-word / first-last-letter password readings. It does not close the broader 161-hint instruction chain.
