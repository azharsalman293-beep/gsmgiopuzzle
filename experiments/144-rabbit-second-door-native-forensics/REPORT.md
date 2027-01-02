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

## Execution and source review — 2027-01-02

- GitHub Actions run: [53275277006](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53275277006), completed successfully.
- Artifact: [experiment-144-rabbit-native-forensics, ID 18457100622](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53275277006/artifacts/18457100622); ZIP SHA-256 `ac71ce380dc0b8d8f3fa564572019e22df56bf2ec8b4fd11af31980f4a9d8b9e`.
- Six native source images were inventoried: four dated creator-hint screenshots and both preserved copies of the first poster. The 33-image hint PNG corpus contains no exact duplicate groups.
- Both poster copies are byte-identical: file SHA-256 `38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830`, 29,931 bytes, 1048×1556 pixels. Their Git blob SHA is `4e727182dc7cd07e5d3e6d999ed585d740ea891a`.
- The old 069 script refers first to `follow_the_white_rabbit.png`, which is not present in the current branch tree; it explicitly falls back to `puzzle.png`. The two preserved `puzzle.png` copies match exactly, so the fallback source is identifiable and consistent.
- Manual native-scale review confirms the 2021-12-02 creator screenshot spells the hint as “There is / Another / D / O / O / R”. The 2021-12-25 creator screenshot explicitly says this earlier hint still applies, that prime numbers are required, and that some characters must be “zeroed out”. The 2020-01-14 creator screenshot links the work back to the first puzzle piece, yellow/blue numbers, and the rabbit's nest. The 2020-08-02 exchange confirms the extra door had not yet been found.
- The PNGs have valid chunk CRCs; screenshot metadata identifies Gnome Screenshot and 2023-08-21 creation times. These are capture/export metadata, not the dates of the Telegram messages. No EXIF or ICC profile is present. No hidden message was inferred from channel LSB counts or metadata.

This review authenticates the clue relationship and source files. It does not itself derive the second door or a key. The next test is limited to a specifically identified gap in the prior prime/zeroing family (Experiment 145).
