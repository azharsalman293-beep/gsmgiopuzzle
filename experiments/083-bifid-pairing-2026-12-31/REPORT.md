# Experiment 083 — Bifid pair provenance and the 10/49 boundaries

Date: 2026-12-31  
Base: `codex/experiment-082-restriction-map-20261230`

## Purpose

Continue from K01 without repeating the order-restriction test. Establish what the two source-pair cutoffs mean in the primary Bifid construction, then isolate the remaining two-half object for the next test.

## Primary reconstruction

The live SalPhaseIon response contains a 91-character lead and a 570-character tail. The Bifid square is built from the unique characters of the lead, followed by the unused characters of `ABCDEFGHIKLMNOPQRSTUVWXYZ`.

For the 570-character tail, the full-period Bifid coordinate stream has 1,140 entries. Splitting it into two 570-entry halves and recombining gives, for each pair index `k=0..284`:

- decoded even position `2k`: row-coordinate of `TAIL[k]` combined with row-coordinate of `TAIL[k+285]`;
- decoded odd position `2k+1`: column-coordinate of `TAIL[k]` combined with column-coordinate of `TAIL[k+285]`.

This is the primary two-half pairing. It is not an arbitrary reordering of the decoded output.

## Boundary evidence

The decoded prefix begins:

```text
BTCSEEDDEOEMCKEADHBS...
```

The first ten odd-rail symbols are:

```text
TSEDOMKAHS
```

That is `SHAKMODEST` reversed. The K01 cutoff `source_pair >= 10` removes these first ten pair positions. The I/O filter removes the `O`, so nine of those ten positions were present in the retained 256-item set.

The first 49 decoded pairs (98 characters) are `BTCSEED` followed by the 91-character block, ending in `Z`. Therefore `source_pair >= 49` removes a known prefix, not an unexplained cryptographic boundary.

After pair 49, the two raw source spans are:

- `TAIL[49:285]` — 236 characters
- `TAIL[334:570]` — 236 characters

Together they are the 472-character suffix, split into two equal 236-character halves. This is the clean object for the next Yin-Yang / superposition investigation.

## K01 interpretation correction

K01's `D=0 / YES` results across the three restriction comparisons are not evidence of a key. Each restricted set is a subset of the full ordered set, and retaining original indices necessarily preserves relative order. The experiment successfully exposed the restriction relation, but the order-preservation statistic is tautological under that construction.

Do not repeat the same parent/subset order test.

## Bounded follow-up tested

A bounded 1:4 interpretation was tested on the two 236-character halves:

- reshape each half as 59 groups of four;
- compare each four-symbol group with one sampled symbol from the other half;
- test the four possible sample offsets;
- test prime weights 2, 3, 5, 7 across each four-symbol group;
- test add/subtract/reverse-subtract/multiply combinations.

The tested family did not yield a readable stream or a verified terminal-blob plaintext. This is a closed negative family, not proof that the broader clue is exhausted.

## Next open work

1. Work from the exact two 236-character source halves, preserving their original order and pair alignment.
2. Treat `Yin-Yang` and the creator's `superpositions` wording as a constraint to combine the two halves, not as permission for arbitrary permutations.
3. Revisit `temporary dissemination` as a spread-then-restore operation, with the prime basics 2, 3, 5, 7 acting as the only allowed small parameters.
4. Keep the final AES blob as the oracle; a candidate is not a solution until it decrypts to intelligible content and the two private-key checks pass.

## Reproduction

Run:

```bash
python experiments/083-bifid-pairing-2026-12-31/reproduce.py
```
