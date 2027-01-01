# Experiment 131 — Independent audit of the 23/16/7 endgame and remaining bridge
Date: 2027-01-01

## Objective
Continue from Experiment 130 by checking whether the independent public research archive contains already-executed, reproducible tests of the 23/16/7 structure that are absent from the user's working repository, and isolate the actual remaining work.

## Sources examined
Pinned public repository `dqbq/gsmgiopuzzle`, commit `406ccc92142cb775541540026d0a35ef43122951`:
- `experiments/074-oracle-recheck-2026-11-29/scripts/b07_prime_reinsertion.py`
- `experiments/074-oracle-recheck-2026-11-29/results/b07_prime_reinsertion_report.json`
- `experiments/074-oracle-recheck-2026-11-29/results/b08_zeroing_yinyang_report.json`
- `experiments/075-digitstream-blobs-2026-11-29/results/c07_prime_closure_audit_report.json`
- `dead_ends.md` Dead End #8 and #11
- `hypothesis_tree.md` H-DIM-003

This is a source and result cross-audit. The scripts were read from GitHub; they were not executed in this turn. Counts below are taken from their committed result JSON and closure report.

## Verified independent tests already performed

### B07 — prime-basics reinsertion
The test registered 8 rules across three families:
- R1: restore prime-basic symbols from removed TAIL source blocks at original offsets (both, first, second).
- R2: insert the ordered block `bceg` at the retained-span junction, start, or end.
- R3: insert `b,c,e,g` at numeric positions 2,3,5,7 under both index bases.

It tested two serializations per rule and three SHA scalar forms. The committed closure reports:
- 8 rules
- 16 materials
- 48 scalars
- 96 address derivations
- positive control PASS
- 0 prize-address hits

The JSON has no plaintext score or prefix-match field. Therefore there is no defensible near-miss signal to pursue from this family.

### B08 — zeroing plus a pre-registered yin-yang condition
The committed definition required all three:
1. at least one character was zeroed;
2. output length was even and at least 2;
3. the A1Z26 sums of the two equal halves were exactly equal.

It tested 42 operations (12 vacuous, 30 non-vacuous), producing 29 distinct streams / 58 materials / 116 address checks:
- positive control PASS
- 0 operations reached the pre-registered yin-yang condition
- 0 prize-address hits

Thus the exact zeroing-and-equal-half-sum family is closed at its enumerated set.

### Related Chain-4 marker-operation family
The same archive's Dead End #11 records a 7-way × 5-state elliptic-operation test on the 35 Chain-4 scalars and seven 0x77-marked blocks:
- layouts A–D, marker-position-to-operation assignments, per-stream/layout-sum/sequential-chain candidates;
- 420 point checks;
- 0 target hits.
The operation assignment was underdetermined by the source. This closes those pre-registered variants, not every conceivable operation.

## The genuinely remaining bridge
H-DIM-003 is a structural correspondence, not a key derivation:
- 161 = 7×23 (creator hint tokens);
- 69 = 3×23 (Genesis source literal);
- 1,152 = 24×3×16 (ciphertext layer: 24 groups, 3 AES blocks/group, 16 bytes/block);
- 35 = 7×5 (Chain-4 scalars / marker layout).

The independent archive has already rejected:
- direct Tier 1/2/3 hashes and group-sum/mod-35 routing;
- one-marker-per-group;
- distinct S2/S7-pair-to-24-group addressing (shuffle-consistent);
- the tested 7×5 marker layouts and the B07/B08 variants.

The one constrained open bridge remains: an artifact-derived function assigning the 24 groups at the 1,152-byte ciphertext layer, or an independently specified operation for the 7×5 marker matrix. The archive explicitly does not provide either function. We must not fabricate an address formula, enumerate arbitrary mappings, or relabel an old negative as a new test.

## Decision / next action
Do not rerun B07, B08, the 420-point D07 family, or the 4,674-check 161-token matrix family. The next productive task is a primary-source audit of the exact phase3.2 capture around the quoted reinsertion/23-16-7 instruction and the ciphertext assembly, looking for an explicit addressing or operation rule. If no such rule exists in the source, record the bridge as underdetermined rather than generating speculative key candidates.

## Result
No private-key candidate derived. No funded target matched. This experiment imports important independently executed negatives into the user's working record and narrows the next step to a primary-source rule search.
