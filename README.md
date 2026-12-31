# GSMG 5 BTC Puzzle — Autonomous Forensic Cryptanalysis

This repository is an evidence-first investigation of the GSMG.IO Bitcoin puzzle. It preserves source artifacts, records exact transformations, reproduces public claims, and maintains falsifiable hypotheses.

## Status

**The puzzle is NOT SOLVED.** No private key or prize mechanism has been independently established.

Latest continuation, experiment 083 (2026-12-31): reconstructs the full-period Bifid pairing and explains the source-pair cutoffs. The first ten odd-rail symbols are `TSEDOMKAHS` (reversed `SHAKMODEST`); the first 49 decoded pairs are `BTCSEED` plus the 91-character block ending in Z. The remaining source suffix is two aligned 236-character halves: `TAIL[49:285]` and `TAIL[334:570]`. K01's D=0 order-preservation is a subset-order tautology, not key evidence. See the [current report](experiments/083-bifid-pairing-2026-12-31/REPORT.md) and [continuation](experiments/083-bifid-pairing-2026-12-31/CONTINUE.md). The puzzle remains unsolved.

Previous continuation, experiment 071 (2026-10-14): the Bifid text splits as `BTCSEED` (7), a
91-letter block ending in its sole `Z`, and a 472-letter suffix. Header plus
suffix has 479 letters, matching the canonical yellow-prime sum and Architect
`PRIVATEKEY` offset; Architect offset 472 begins `TAKETHEPRIVATEKEY`.
These computations are confirmed; the proposed removal/prime operation is open.
The suffix also maps exactly back to two source spans. Ninety-six base25/AES
readings, 70 aligned bridge materials and 15 source/prime readings give no prize
match. See the [previous report](experiments/071-endpoint-instructions-2026-10-14/REPORT.md)
and [previous continuation](experiments/071-endpoint-instructions-2026-10-14/CONTINUE.md).

Previous continuation, 2026-10-13: the reversed Bifid even channel ends in
`SHAKMODEST`. Together with `BTCSEED`, this uniquely identifies the LEAD-derived
square among all 362,880 fixed-method key orders. The older `YOUWON` cross-stage
link is independently reproduced. The prime-weighted 479 Architect pointer
remains promising. All static even256 letter-to-bit maps in two directions
(16,777,216 mapping/order combinations), 3,000 fixed wallet-derived keys, and
bounded header-password readings miss the exact prize gates. Read the
[previous report](experiments/070-binary-partitions-2026-10-13/REPORT.md) and
[previous continuation](experiments/070-binary-partitions-2026-10-13/CONTINUE.md).
Snapshot 072 supersedes these earlier priority lists. No prize key was found.

The strongest unresolved branch is the creator-specified operation on the two aligned 236-character source halves. Experiment 083 establishes their exact Bifid pairing and boundaries; the `Yin-Yang`, `superpositions`, and `temporary dissemination` instructions remain unparameterized. No candidate has passed terminal AES decryption and both target oracles.

## Evidence policy

- `raw/` contains untouched source artifacts and is immutable.
- `derived/` contains transformations and analysis outputs; every significant output must identify its parent artifact hashes.
- `scripts/` contains deterministic computational experiments.
- `experiments/` contains experiment-specific manifests and reports.
- `evidence.md` separates directly observed facts from inference and hypotheses.
- `discoveries.md` and `dead_ends.md` are append-only research logs.
- No script submits forms, signs messages, broadcasts transactions, or sends candidate secrets to external services.

A readable plaintext, valid hash, valid WIF, valid address, successful padding check, or matching length is not proof of the intended path by itself.

## Layout

- `raw/web/` — live and archived HTTP captures.
- `raw/github/` — preserved public repositories and issue material.
- `derived/transcriptions/` — byte/code-point-preserving page analysis.
- `derived/crypto/` — cryptographic transformations and controls.
- `derived/bitcoin/` — offline verification and cached read-only chain queries.
- `scripts/` — intake, hashing, analysis, and validation tools.
- `experiments/` — reproducible run records.

## Initial sources

Primary candidates:

- `https://gsmg.io/puzzle`
- `https://gsmg.io/theseedisplanted`
- `https://gsmg.io/choiceisanillusioncreatedbetweenthosewithpowerandthosewithoutaveryspecialdessertiwroteitmyself`
- `https://gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32`

Secondary sources:

- `https://github.com/puzzlehunt/gsmgio-5btc-puzzle`
- `https://github.com/Naddiseo/gsmgio-5btc-puzzle`
- `https://github.com/jackdevs66/GSMG5_CDuality`
- Public issue and comment records, labeled by source and date.

## Reproduction

The intended workflow is:

```text
python3 scripts/intake_web.py --help
python3 scripts/intake_github.py --help
python3 scripts/hash_artifacts.py
python3 scripts/build_inventory.py
python3 scripts/transcribe_salphaseion.py
python3 scripts/reproduce_public_claims.py
python3 scripts/crypto_vectors.py
python3 scripts/bitcoin_verify.py --help
python3 scripts/verify_repository.py
python3 -m pytest
```

Network collection is read-only. Captures are timestamped, hashed, and never overwritten. The runtime fingerprint and exact commands belong in experiment reports.

## Current position

The repository began empty on 2026-09-03. Initial public-source review found a live puzzle image, live phase pages, a live SalPhaseIon/Cosmic Duality page, historical GitHub artifacts, and contradictory recent solution claims. Artifact intake and independent reproduction are required before any solution status can change.
