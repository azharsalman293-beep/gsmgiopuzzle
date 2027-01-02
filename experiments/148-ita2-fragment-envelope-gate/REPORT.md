# Experiment 148 — exact ITA2 fragment against known envelopes

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting execution**  
Puzzle status: **NOT SOLVED**

## Rationale

Experiment 147 produced one candidate fragment, `NOTE E ETNAHC AO`, from the rabbit bitmap after prime-indexed deletion and standard ITA2 decoding. This experiment tests only that exact fragment and direct representations of its 28-code / 140-bit source against the existing registered AES envelope inventory. It does not invent additional phrases or reorder the text.

## Frozen candidate representations

1. Visible text with spaces: `NOTE E ETNAHC AO`.
2. Visible text without spaces.
3. The 28 raw ITA2 code bytes, including NUL/CR/LF control values.
4. The 140-bit prime-deleted stream packed into 18 bytes.

For each representation, test raw bytes, SHA-256 digest, SHA-256 hex ASCII, and double-SHA-256 digest. Duplicate byte materials are deduplicated.

## Frozen targets and controls

- Seven established C04 blobs B1–B7, built by the existing pinned C04 source.
- B8, the distinct 96-byte Salted__ Phase-3.2 notebook AES blob pinned by Experiment 104.
- Four established forms only: F1 EVP SHA-256 Salted__, F2 EVP MD5 Salted__, F3 SHA-256 key / zero IV, F4 raw 32-byte key / zero IV.
- The full existing C04 positive/negative control suite must pass before candidate results are accepted.

No new KDF, arbitrary phrase expansion, word reversal, Caesar shift, anagram, or new ciphertext source is permitted.

## Execution — 2027-01-02

- GitHub Actions run: [53276529521](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53276529521), completed successfully.
- Artifact: [experiment-148-ita2-fragment-envelope-gate, ID 18456422980](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53276529521/artifacts/18456422980); ZIP SHA-256 `abe93c503c271d43d98aaf9d5eb4e46d17cd3f0629f0e618811cfe6b4c36238c`.
- The full C04 control suite passed. Sixteen unique candidate materials were tested against eight registered blobs (B1–B8) using the four established AES forms: 248 attempts, 264 inapplicable/skipped combinations.
- Two padding-valid records were produced, but they are the same effective AES key: `visible_text_no_spaces/raw` with F3 and `visible_text_no_spaces/sha256_digest` with F4 both use SHA-256(`NOTEEETNAHCAO`) as the AES key. They yield the same 1,327-byte plaintext (SHA-256 `b62dfe105e9eaee4a5904e1e1986f120d784d63ca923a2e17d387f94d6fa91ee`) with printable ratio 0.3775.
- Structured plaintext hits: 0. A04 letter-gate hits: 0. Direct scalar/target matches: 0. The output is not the known 1,327-byte Cosmic plaintext (its pinned SHA-256 is different).

**Verdict: BOUNDED NEGATIVE.** The exact ITA2 fragment and its direct representations do not open any registered envelope under the four established AES forms. The two padding events are one equivalent key and are not readable plaintext.
