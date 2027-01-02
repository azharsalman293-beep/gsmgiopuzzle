# Experiment 147 — prime-deleted rabbit bitmap / ITA2

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting execution**  
Puzzle status: **NOT SOLVED**

## Rationale

Experiment 146 isolated the rabbit overlay as a 13×14 bitmap: 182 bits, 37 black pixels. There are exactly 42 one-based prime positions through 182. Deleting those positions leaves 140 bits, exactly 28 groups of five. This makes standard 5-bit ITA2/Baudot a specific, low-parameter encoding hypothesis. The 2021-12-25 creator hint authenticates primes and character zeroing; the choice of ITA2 is an analyst hypothesis, not a creator instruction.

## Frozen test

- Use the same 13×14 rabbit residual bitmap and source SHA-256 as Experiment 146.
- Delete one-based prime positions 2…181 (42 positions), yielding 140 bits.
- Decode as 28 standard ITA2/Baudot five-bit codes.
- Test all eight rotations/reflections, both bitmap polarities, and both MSB-first / LSB-first bit orders (32 variants).
- Preserve NUL, CR, LF, FIGS and LTRS as control tokens; visible text is reported separately.
- Run a deterministic 10,000-sample permutation null with 37 ones in 182 positions, applying the same transform/bit-order family.
- Positive control: encode/decode `GSMG NOTE` through the standard letters-mode table.

No further shifts, Caesar substitutions, anagrams, arbitrary segmentation, external phrase dictionaries, or cryptographic gates are allowed in this experiment.

## Interpretation

A NOTE substring is only a fragment. A full coherent plaintext or independent creator corroboration is required before treating the output as a lead; no private-key or prize match is claimed.

## Execution — 2027-01-02

- GitHub Actions run: [53276244558](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53276244558), completed successfully.
- Artifact: [experiment-147-rabbit-prime-deletion-ita2, ID 18455959392](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53276244558/artifacts/18455959392); ZIP SHA-256 `62de540612e94d1524b629eaca10e76993af65d6d7b2c8830769e9694c9756a8`.
- Prime deletion reduced 182 bits to 140, yielding 28 five-bit ITA2 codes. Exactly one of 32 registered variants contained the fragment `NOTE`; its visible text is `NOTE E ETNAHC AO` (with NUL/CR/LF controls in the full code stream). `ETNAHC` is the reverse spelling of `CHANTE`, but this is not interpreted as a message.
- The 10,000-mask permutation null produced a `NOTE` substring in 66 samples (0.66%) and reproduced the exact full candidate text in zero samples. This makes the fragment worth retaining, but the null model is not proof of creator intent.
- The standard ITA2 positive control passed.

**Verdict: CANDIDATE FRAGMENT ONLY.** No coherent plaintext, AES opening, private key, or prize match has been established. Do not promote this to a solution. The next step is to check whether the exact control-bearing ITA2 stream is compatible with a known downstream envelope, without arbitrary reordering or phrase expansion.
