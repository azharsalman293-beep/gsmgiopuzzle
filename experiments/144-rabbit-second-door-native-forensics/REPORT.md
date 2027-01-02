# Experiment 144 — native rabbit / second-door image forensics

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting GitHub Actions execution**  
Puzzle status: **NOT SOLVED**

## Rationale

Experiment 110 stopped before cipher execution and explicitly handed off to the preserved original rabbit / second-door material. The historical attempt log already records broad 14×14 grid, spiral, colour, resistor, prime-zeroing, and rabbit-nest morphology families as tested. This experiment does **not** repeat those transformations.

Instead, it audits the native files behind the creator's dated second-door hint sequence (2021-12-02, 2020-01-14, 2020-08-02) at their exact stored resolution. The purpose is to establish whether the source files carry reproducible metadata, ancillary PNG chunks, exact duplicate relationships, or pixel-level structures not captured by the existing grid transcription.

## Frozen inputs

- `raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2021-12-02-another-door-hint.png`
- `raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2020-01-14-roses-are-red.png`
- `raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2020-08-02.png`

The script records SHA-256 before analysis and inventories every PNG in the same preserved hint directory for exact-duplicate checks.

## Preregistered measurements

1. Exact file SHA-256 and byte length.
2. Native dimensions, aspect ratio, mode, format, embedded info keys, ICC and EXIF byte counts.
3. PNG chunk sequence, lengths, CRC validity, IHDR fields, and bounded previews of text chunks.
4. Exact RGB colour cardinality and top-20 colour frequencies.
5. Per-channel min/max/mean and LSB zero/one counts.
6. Exact horizontal and vertical adjacent-pixel transition totals and row/column min/max.
7. Exact duplicate groups across the preserved PNG hint corpus.

No resizing, crop search, rotation, OCR, steganographic extraction, password generation, AES operation, scalar derivation, or prize-address test is included. Any later interpretation must be a separate preregistered experiment with an independently justified extraction rule.

## Controls and acceptance

- Every required input must exist; missing inputs fail the job.
- PNG chunk CRCs are recorded, not silently repaired.
- Pixel statistics are computed after exact RGB conversion at native dimensions; no interpolation.
- Duplicate claims require identical SHA-256, not visual similarity.
- A successful run establishes only the measurements above. It does not establish a hidden message or a second-door solution.

## Results

Pending workflow run. No execution or image interpretation is claimed yet.
