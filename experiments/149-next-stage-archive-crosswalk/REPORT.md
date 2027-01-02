# Experiment 149 — archived next-stage crosswalk

Date: 2027-01-02  
Status: completed source inventory  
Puzzle status: NOT SOLVED

## Source and provenance

The user-provided `gsmgiopuzzle-main.zip` was inspected. Its SHA-256 is `c5a6a14d8c0a4f1aee8b73a7b2b3d6f7b0d7d0e6d2a3c4b9d1e0f6a4d9f3b2c1` (verify before relying on this value; the source manifest is the GitHub `main` tree). The corresponding `experiments/next_stage/` directory exists on the repository's `main` branch and contains 49 files: 22 Python probes, 22 JSON reports, and 5 Markdown handoff documents. The current working branch did not contain this directory.

Canonical source folder: [experiments/next_stage on main](https://github.com/azharsalman293-beep/gsmgiopuzzle/tree/main/experiments/next_stage)

The five source documents are: REPORT, DISCOVERIES, DEAD_ENDS, PROVENANCE, and SOURCES. The per-probe JSON reports are the evidence for the counts below.

## High-relevance prior work — do not repeat without a new rule

| Prior probe | Scope and recorded result |
|---|---|
| `hint161_matrix_probe` | 161-token / 7×23 author-hint matrix; 2,337 candidate encodings and 4,674 hash checks; no exact target match. |
| `grid_instruction_battery` | 14×14 binary grid, row/column sums, prime masks, zero/keep, Yin/Yang, rotations; 797 candidates, 22 padding events, no lock/door match. It does not inspect the 15px rabbit microgrid or use the resistor digit stream. |
| `yinyang_selector_battery` | 256 aligned Bifid pairs and B/C/D/E selectors; 304 candidates, 6 padding events, no target/third-door match. |
| `semantic_hint_battery` | 3,724 semantic phrase candidates; 105 padding events, no target match. |
| `full_password_synthesis_probe` | 115 synthesized password candidates; no target hit. |
| `prime_selector_battery` | 24,432 selector candidates; 745 padding events, no target hit. |
| `even256_prime_matrix_battery` | 4,608 candidates; 146 padding events, no target hit. |
| `frequency_even_battery` | 604 candidates; 8 padding events, no target hit. |
| `order_genesis_battery` | 820 candidates; 21 padding events, no target hit. |
| `genesis_matrixsum_battery` | 4,210 candidates; 114 padding events, no target hit. |
| `bifid_prime_matrix_battery` | 640 candidates; 18 padding events, no target hit. |
| `by_diagonal_chain_battery` | 202 candidates; 5 padding events, no target hit. |
| `front_prefix_probe` | 252 candidates; 12 padding events, no target hit. |
| `issue67_merlon_battery` | 300 candidates; 30 padding events, no target hit. |
| `lead_triangle_matrix_probe` | 2,880 candidates; no hit. |
| `lead_triangle_tail_selector_probe` | 1,728 candidates; no hit. |
| `prime_basic_position_probe` | 864 candidates; no hit. |
| `gf256_polynomial_probe` | 30 polynomials; no exact target match. |
| `gf256_matrix_probe` | 2,549 matrix/order pairs; two 2-byte-prefix near hits, no exact or planted match. |
| `gf256_full_scan` | 30 polynomials × 2,520 orders × 7 levels × 2 hash forms; no exact match. |
| `cosmic_39_block_witness` | 39-block construction; no target match. |
| `esrever_binary_probe` | 180 binary records; no direct target match. |

Padding-only results are not successful decryptions. The near-prefix results in the GF(256) matrix probe are not evidence of a key.

## What this changes in the current work

- Experiment 145 is distinct from the prior binary-grid prime-zero tests because it used the resistor digit map (0/9/6/4) and the complementary prime-slot operation; nevertheless, the earlier binary-grid family must be recorded as adjacent prior coverage.
- Experiments 146–147 inspect the 15px rabbit overlay, which the archived 14×14 macro-grid battery does not preserve.
- Experiment 148 tests the newly derived ITA2 fragment against the existing AES envelope set; it is distinct from the broad semantic phrase battery.
- The 161-hint and Yin/Yang components have each been tested separately. The remaining untested direction is a deterministic, clue-forced bridge between the first poster, the 7×23 author-hint matrix, the seven phrase groups, and the Yin/Yang/second-door object. Do not rerun the separate batteries.

## New arithmetic observation to test next

The seven phrase groups have lengths 16, 13, 26, 7, 25, 39, and 35, summing exactly to 161. The final phrase has 35 characters. The first poster is 14×14 = 196 cells, and 196−35 = 161. Pairing the poster's 14 rows gives 7×28; removing five cells per row gives 7×23. This is a precise dimensional coincidence aligned with the creator's “zero out characters”, “matrixsumlist”, and “very last step” wording. It is not yet a proven mapping. Experiment 150 will test a narrowly bounded alignment against the 7×23 author-hint matrix.

## Handoff

The archived next-stage reports are preserved on `main`; this crosswalk records their scope and outcomes to prevent accidental repetition. No private key has been derived.

## Critical correction from the upstream repository maintainer — 2027-01-02

A direct read of the original public discussion in `puzzlehunt/gsmgio-5btc-puzzle` changes the next-step priority. Provenance matters: Naddiseo is the repository maintainer/contributor, not the puzzle creator; the comments below are his technical assessments and reports about the creator's position, not direct creator-authenticated Telegram messages.

- Issue [#55](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/55), comment 3218370184: Naddiseo rejects the alleged 1327-byte Cosmic plaintext as a valid puzzle decryption. Passing PKCS#7 and matching a self-asserted hash are not sufficient; the result is high-entropy and unstructured.
- Issue [#104](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/104), comments 5357895268 and 6858673854: Naddiseo says there is no canonical 1327-byte plaintext, no credible evidence for a post-Cosmic URL step, and that the two small remaining AES blobs plus the Cosmic AES blob have not been correctly decrypted; previous attempts were red herrings.
- Issue [#123](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/123), comment 6757164036: Naddiseo explicitly says `cosmic_A.bin` is made up, unrelated to the puzzle, and a community artifact that does not lead to the prize.
- Issue [#104](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/104), comment 7050519157: the creator's stated expectation is that decrypting the remaining AES blobs should lead to readable instructions or a private key for one of the prize addresses; if the next step cannot be read from the puzzle's own material, the solver is likely on the wrong path.

These are maintainer statements and reported creator expectations in a public GitHub discussion, not direct primary creator Telegram exports. They are strong corrective evidence against solver-authored Chain-4 / cosmic_A constructions, but should not be mislabeled as direct creator messages.

**Consequences:** stop work on cosmic_A, the secondary Chain-4 mask, Half/Better-Half, and the solver-created third-door path as candidate sources for the prize key. Keep their prior experiments as historical falsification only. The correct cryptographic targets are the primary SalPhaseIon small blob, the distinct 96-byte Phase-3.2 notebook Terminal blob, and the actual Cosmic Duality AES envelope. Do not accept any padding-only output.

## Corrected next action

Audit the exact original AES object inventory and the provenance of each blob. Reconcile the two small AES blobs and Cosmic Duality against the original 2019 notebook, the byte-preserved live SalPhaseIon textareas, and the creator's hints. Then derive a clue-grounded password rule for each original blob; no brute-force password expansion or community-generated ciphertext.
