# GSMG.IO 5 BTC Puzzle — Continuity & Transfer Pack
Date: 2027-01-01
Repository: https://github.com/azharsalman293-beep/gsmgiopuzzle
Working branch: codex/experiment-110-screen-line-stop-20270101
Source repository: AppleLamps/combined-puzzle
Pinned source commit: c48349a0ccb4fcb363dc79221925e17b9a7a8d08

## Purpose of this document
This is a handoff/continuity note for continuing the public GSMG puzzle investigation from another ChatGPT account. It is not a claim that the puzzle is solved. It summarizes confirmed source facts, the creator-authored pipeline, major experiment findings, and the exact current stopping point. The repository's experiment reports remain the detailed evidence archive.

## Working rules
- Preserve all established clues, corrections, provenance, failed tests, and exact stopping points.
- Distinguish creator-authored clues from solver hypotheses and assistant-derived interpretations.
- Do not repeat completed tests unless a new coverage gap is identified.
- Do not claim a private key is recovered unless an independently verified candidate matches one of the funded prize targets.
- User intends to test a derived candidate personally; assistant's role is to derive and verify candidate(s), not to ask user to re-extract known clues.
- Keep meaningful progress in this GitHub repository and Gmail.
- Do not merge PR #17 unless explicitly instructed.
- Scripts committed to GitHub are not executed merely by being committed. Report execution status truthfully.
- No background work occurs between turns.

## Creator-authored pipeline
Creator's stated order (2023-02-23):
yellowblueprimes -> matrixsumlist -> lastwordsbeforearchichoice -> yinyang

Important creator hints:
- 2020-01-14: “Roses are White but often Red. Yellow has a number and so does Blue. Go back to the first puzzle piece without further ado. It might have shown you only one door, beware that the rabbits nest may contain a whole lot more.”
- 2020-05-11: “who knows what you'll find after opening the 2nd door. The price is in half, but what does it mean”
- 2021-12-02: “There is / Another / D O O R”
- 2021-12-25: another-door hint still applies; prime numbers required; some characters need to be zeroed out.
- 2021-12-31: only date given away is Neo passport expiry 11-09-2001.
- 2022-12-11: creator called the Time-Life Cosmic Duality cover “That is very specific” / “scary specific.”
- 2023-01-08: “provided a very specific hint already” about same object.
- 2023-01-09: prime number important.
- 2023-02-23: pipeline above.
- 2023-08-06: once you hit “ying yang,” solve same day.
- 2025-04-28: when yingyang is reached, 2 hours max; “It's the next phase.”
- 2026-03-03: creator only needs to look at the address; next phase prize taken quickly.
- 2026-07-12: close friends best chance; hidden laptop untouched in years contains actual answer; 5 BTC not actual prize, only tiny fraction; SalPhaseIon 100% solvable; stable qubits fallback if wrong.
- 2026-07-16: “Lately, I'm working with many NOTES” (ambiguous; not proof of musical notes).
- 2026-11-10: final key derivable from published material only; “Everything is on zeh interweps.”
- 2026-11-13: “AI can't see this tiny nudge it needs to progress” (#81819); no artifact/operation mapping established.
- #81658: creator says does not run server, ask K1ng; not permission to access server.

## Main poster facts
From gsmg-puzzle-kit/matrix.json:
- 14x14 cell grid, 196 bits; K=black/1, B=blue/1, W=white/0, Y=yellow/0, F near-white anomaly/0.
- Authenticated spiral starts top-left, proceeds down, counterclockwise inward.
- Decodes to gsmg.io/theseedisplanted.
- Blue spiral indices (0-based): 7,15,23,31,47,55,63,87,95,103,111,127,135,159,183.
- Yellow indices: 39,71,79,119,143,151,167,175,191.
- Counts: Blue 15, Yellow 9.
- QR decodes to https://www.blockchain.com/btc/address/1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe.
- F cell row7 col4 (0-based), row-major 1-based index 103.
- Rabbit ink overlays cells rows6–8 cols6–9; four center cells spiral192–195 are white (0000). Rabbit is pictorial; image audit found no clear QR/data payload.
- B/Y markers total 24.

## DBBI / first-puzzle facts
Raw string:
dbbibfbhccbegbihabebeihbeggegebebbgehhebhhfbabfdhbeffcdbbfcccgbfbeeggecbedcibfbffgigbeeeabe
- Parsing b or be as prime markers yields 83/84-cell alternatives; 84-cell parse ends with ordinary e.
- 23 prime slots, 16 single b markers, 7 be markers in the 84-cell parse; 61 ordinary positions.
- b -> 2 -> B -> Blue and be -> 25 -> Y -> Yellow maps to 22/23 poster colours; marker 21 mismatch and poster colour 24 unpaired. This is structural correlation, not proof that 23/16/7 are the final cipher recipe.
- Tested readings include exact/reversed digit streams, carried-code matches, gap sums and boards, prime-cell zeroing, A1Z26/mod26/ASCII/bytes, and lastwords count-back. None passed.
- “First or zero” concerns first puzzle piece indexing, not a universal index convention.

## Funded targets and correct gate
Canonical source: solver/targets.py in pinned source commit.
- Half address: 1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe
- Better Half address: 17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa
- Half has a published uncompressed public point and HASH160.
- Better Half has HASH160 only (no exposed public point).
- targets.gate_scalar / gate_point checks Half's exact public point, both serializations' Half HASH160, and both serializations' Better Half HASH160.
- Use this canonical dual-prize gate, not older local Half-only checks.

## Major experiment ledger (high-level)
- Exp105: 24 B/Y markers mapped to primes 2..89; Blue=484, Yellow=479; zeroing Blue 5 balances 479/479. Architect plaintext contains PRIVATEKEY at offset 479. 546 clue-derived materials, 14,178 scalar derivations, 10,693 unique; no WIF or target-address matches in that bounded test.
- Exp109: TAIL570 rails 285 each; tested 24 combinations of prime p={2,3,5,7}, masks A/B/both, zero/delete vs replace; no exact equal-half balance.
- Exp111: Rabbit image 350x350, 14x14 grid 25px cells; no metadata/trailing chunks; four center cells after 192-bit payload are 0000.
- Exp112: Phase2 plaintext 648 bytes; token block # X 2 S H 4 Y 0 Q B 15 #. Q->QWERTYUIOP extension; B=(5i-i)^2; H puzzle answer * -1 +/-42; S=cha' + (vagh*jav)=32; X/Y unresolved. Existing bounded tests did not yield unique X2SH-to-VIC operation.
- Exp113: Looking Forward (1969, Kenneth S. Keyes Jr/Jacque Fresco) lead creator endorsed “Bingo”; selector unresolved.
- Exp115: no proven threshold key split.
- Exp117: NOTES clue unresolved; banter not proof of musical notes.
- Exp118: matrixsumlist broad routes tested; exact operation/recipient unresolved.
- Exp119: common cross-camp assembly of 600 strings; SHA and double SHA, 1,200 derivations, no prize HASH160 match.
- Exp120: creator says final key derivable from published material; tiny nudge #81819 not mapped; 42 not confirmation.
- Exp121/122: extra J clue and 42 coordinate clarifications; typo-stream insertions and prime ordinal conventions remain hypotheses, not creator-confirmed operation.
- Exp123: WITVEEN / TOE / Hill 3x3 HJWITVEEN determinant -7 mod26 invertible; no readable plaintext.
- Exp124: WITVEEN lead structural, not key route; 96 Chain4 models / 13,440 decryptions negative.
- Exp126: Architect plaintext 1,539 chars; PRIVATEKEY begins offset 479; 484 is T inside PRIVATEKEY, not KEY start. v71/v76/v78 bounded AES/scalar tests did not recover key.
- Exp127: BPART under-specified; DBBI selector anchor 21 absent; FAED 2x285 sums/masks and anchors 5/479/484 already broadly tested.
- Exp129: Row Selector tested 32 models (16 structurally valid +16 invalid), no AES trials or plaintexts. Other reports cite 34,272 SalPhaseIon AES trials, 135 pad-1, 270 downstream trials, one Terminal pad-valid, no key.
- Exp130: creator hint image 2023-02-23: 161 bytes, low 3 bits 110; bit-reverse each byte and reverse token order recover creator pipeline string. Upper 5 bits form 7x23 matrix. 2,337 candidates, 4,674 checks, zero exact target HASH160; source-supported bridge linking 23-object, 16-encryption object, 7-password object remains unresolved.
- Exp131: B07 prime-basics reinsertion 8 rules/16 materials/48 scalars/96 address derivations; B08 zeroing + preregistered yin-yang 42 operations (12 vacuous, 30 non-vacuous), 29 streams/58 materials/116 address checks; Chain4 marker family 35 scalars/420 checks. Archived cross-audit, not fresh execution.
- Exp132: Inner cell-18 blob 128 Base64 chars=96 bytes, Salted header +80 ciphertext, salt b45a5e3d827593ca. Outer Phase3.2 separate 3,316 chars=2,448 bytes, salt eefc4c5befc1656a. 1,152-byte ciphertext is derived Chain4, not original.
- Exp133: Chain4 mystery blob is secondary-only, not creator-authenticated Phase3.2; 1,168 bytes from 1,327-byte Cosmic-derived stream with secondary-only XOR mask b657264f2f6e6921.
- Exp134: Phase3.2 hierarchy: outer AES -> Architect speech + VIC -> inner Terminal container. Outer ciphertext 2,432 bytes; plaintext 2,422 bytes. Architect speech via CP1141 then Beaufort yields THEMATRIXHASYOU. VIC checkerboard applied to 149-digit stream and phrase fubcd-king & oracle-queen, thingky mvps yields Half/Better-Half funds sentence. Inner Terminal AES interpretation not solved at that point. Hierarchy solved, not key.
- Exp135: DBBI parse 84 logical cells, 23 prime slots, 16 b markers, 7 be markers; relation to poster is structural, not proven cipher recipe; exact DBBI-as-poster-colour-checksum was solver message, not creator.
- Exp136 conclusion withdrawn; Exp137 corrects it: second_door_yellowblueprimes_audit.py uses both actual funded targets and both serializations. Old JSON: 134 preimages, 678 unique scalar attempts, zero prize matches, 4,020 AES attempts, 11 strict padding hits, no semantic/alternate hits. Bounded negative only.
- Exp138: direct colour-stream audit Better Half gate gap; old color_stream_password_audit.py checks only Half. 40 unique preimages, 3 password forms, 120 pre-dedup records. Empty local Half-only target_scalar_matches is not a dual-target negative.
- Exp139: Yin-Yang audit dual-gate covers 3 candidates associated with canonical spiral F73D92 under direct colour audit's 3 password forms. It does not prove remaining 37 preimages covered.
- Exp141: repository-wide rescan reads committed file contents/encoded representations, not runtime loops. It does not establish that all 120 internal runtime candidate digests were checked. Exact unique scalar count unknown until regeneration/dedup.
- Exp142: executable prepared and committed, not executed. See detailed report and script links below.

## Current stopping point — Experiment 142
Report:
https://github.com/azharsalman293-beep/gsmgiopuzzle/blob/codex/experiment-110-screen-line-stop-20270101/experiments/142-colour-stream-dual-prize-execution/REPORT.md
Script:
https://github.com/azharsalman293-beep/gsmgiopuzzle/blob/codex/experiment-110-screen-line-stop-20270101/experiments/142-colour-stream-dual-prize-execution/colour_stream_dual_gate.py
- Reconstruct 40 unique colour preimages from pinned source generator.
- Create 3 password forms per preimage: raw, SHA256 lowercase-hex text, SHA256 digest bytes.
- Compute SHA256(password), reduce scalar mod secp256k1 N, deduplicate.
- Run targets.self_check, a planted synthetic positive control, and targets.gate_scalar for every unique nonzero scalar.
- Expected JSON: experiments/142-colour-stream-dual-prize-execution/colour_stream_dual_gate_results.json.
- Status: PREPARED, NOT EXECUTED. No positive control result, no scan result, no key recovered.
- Exact next action: execute script in the repository's Python environment; verify imports/syntax, self_check and positive control, then inspect dual-target scan. Do not infer any outcome in advance.

## Important Phase3.2 / Terminal distinctions
- Outer Phase3.2 encrypted artifact: 3,316 Base64 chars, 2,448 bytes total (Salted header + salt + 2,432 ciphertext), SHA256 9d172dc017034564b40eb381fa61e31421f509a08430864c77ccf86cfc8fe784, salt eefc4c5befc1656a.
- Inner cell-18 Terminal blob: 128 Base64 chars, 96 bytes total (Salted header + salt + 80 ciphertext), salt b45a5e3d827593ca.
- Chain4 1,168-byte blob is solver-derived secondary-only, not either original layer.
- Do not conflate these artifacts.

## Repository / workflow
- User repo: azharsalman293-beep/gsmgiopuzzle.
- Working branch: codex/experiment-110-screen-line-stop-20270101.
- Source repo: AppleLamps/combined-puzzle pinned at c48349a0ccb4fcb363dc79221925e17b9a7a8d08.
- Independent archive: dqbq/gsmgiopuzzle pinned at 406ccc92142cb775541540026d0a35ef43122951.
- PR #17 remains open/unmerged, head fix/experiment-104-cosmic-control-id-20261231, commit 32e203dac18757bddc4af97d6e23cfed1f75aff8, base main. Do not merge without explicit user instruction.
- User expects direct repository work and Gmail preservation; only claim scripts were executed when actually run.
- GitHub/Gmail connectors are available; they do not provide arbitrary Python execution.

## Immediate next action
1. Continue from Exp142; do not repeat 138–141.
2. Execute committed script only when a real execution facility is available and permitted.
3. If execution fails, fix the concrete failure and log the exact correction; do not call it a negative result.
4. If it passes, preserve exact counts and all match/no-match output in JSON and report.
5. Continue to next distinct source-supported candidate family only after this bounded test is complete.
