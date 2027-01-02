# Experiment 145 — complementary prime-slot zeroing

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting execution**  
Puzzle status: **NOT SOLVED**

## Source rationale

The creator's 2021-12-25 hint explicitly reaffirms the earlier “there is another door” hint, says prime numbers are required, and says some characters must be “zeroed out.” The 2020-01-14 hint ties the instruction back to the first puzzle piece and its yellow/blue numbers.

The audited 069 script already tested prime-selected spiral digits and the complementary construction that zeroes **non-prime** positions. It did not test the complementary case that zeroes **prime** positions while retaining non-prime digits. This experiment isolates only that missing complement; it does not repeat the previous non-prime-zeroing family.

## Frozen construction

- Canonical poster: `raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png`
- Independent preserved copy: `raw/github/puzzlehunt-gsmgio-5btc-puzzle/working/puzzle.png`
- Both repository blobs have the same Git blob SHA `4e727182dc7cd07e5d3e6d999ed585d740ea891a`; the script also checks the file SHA-256.
- 14×14 grid, same centre-sampling rule as the audited 069 script, down-first inward counter-clockwise spiral.
- Resistor map: black=0, white=9, blue=6, yellow=4.
- Off-white cell treated as either zero or white=9.
- Prime sets are one-based positions p≤91, p≤192, and p≤196.
- For each set, either replace prime positions with ASCII `0` or omit those positions. Non-prime digits remain unchanged.

This gives 12 registered candidate streams before deduplication.

## Gate and controls

Each unique candidate stream is SHA-256-derived through the fixed scalar formats recorded by the script and checked against both exact address strings preserved in the canonical target list. Compressed and uncompressed P2PKH serialization are checked. The positive control verifies scalar 1 against its standard compressed and uncompressed addresses.

No AES/password trials, external wallet calls, transactions, or key imports are performed.

## Interpretation

A no-match result closes only this prime-position complement under the declared grid, prime limits, off-white treatments, deletion/zero semantics, and SHA-256 scalar derivations. It does not disprove the second-door clue or rule out a different operation.

## Execution — 2027-01-02

- GitHub Actions run: [53275423608](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53275423608), dedicated experiment job completed successfully.
- Artifact: [experiment-145-prime-slot-complement-zeroing, ID 18455444284](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53275423608/artifacts/18455444284); ZIP SHA-256 `3463eb2121bc0d1307e679002a80e627373205153b30da1607e7f56b44b40dfc`.
- 12 unique candidate streams and 60 unique scalar derivations were checked. Result: **zero exact matches** against either registered address.
- Both scalar-1 positive controls passed: compressed `1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH`; uncompressed `1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm`.

**Verdict: BOUNDED NEGATIVE.** This closes only the prime-position complement under the exact limits, off-white treatments, zero/delete semantics, and SHA-256 scalar derivations registered above. It is not an AES-password test and does not close the broader second-door clue.
