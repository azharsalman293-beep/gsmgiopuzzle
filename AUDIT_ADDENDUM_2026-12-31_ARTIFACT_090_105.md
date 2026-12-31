# Audit addendum — direct artifact inspection for experiments 090–105

**Date:** 2026-12-31  
**Branch:** `audit/experiment-integrity-2026-12-31`

## Directly verified evidence

The following artifacts were downloaded and their JSON payloads inspected, not inferred solely from the workflow names:

- 090: run 52849513107, artifact 18282055835, 216 attempts, zero padding-valid/gates/hits, controls pass.
- 091: run 52849927339, artifact 18281916028, 216 attempts, zero padding-valid/gates/hits, controls pass.
- 092: run 52850259211, artifact 18280079601, 432 attempts, two padding-valid events, zero plaintext gates/hits, controls pass.
- 093: run 52850582430, artifact 18281937227, repeats the two 092 events only. Both have printable ratios below the sustained-printable threshold, no structured JSON, and gate_pass=false. Controls pass.
- 094: run 52851325245, artifact 18282740987. OCR mode 3 produced 160 tokens; modes 4 and 11 produced the same 161-token output. The report's `all_modes_agree` is false. This is a one-token count discrepancy, not a unanimous OCR result.
- 097: run 52853624454, artifact 18282887582. Reproduces Chain4 plaintext hash and selector; all listed controls pass. XOR mask provenance remains secondary/community-sourced.
- 098: run 52854166810, artifact 18283636580. Exactly 24 attempts, oracle self-check passes, zero hits.
- 099: run 52854800230, artifact 18282169432. 73 materials, 730 attempted, 803 skipped, zero gates/scalar checks/target hits.
- 100: run 52855146669, artifact 18284032703. 150 materials, 1,500 attempted, 1,650 skipped, zero gates/scalar checks/target hits.
- 101: run 52855791281, artifact 18284545989. 58 materials, 580 attempted, 638 skipped, zero gates/scalar checks/target hits.
- 102: run 52856805221, artifact 18284747892. 120 materials, 1,200 attempted, 1,320 skipped, zero gates/scalar checks/target hits. The selected blue-prime-5 zeroing yields 23 active markers and equal blue/yellow totals of 479.
- 104 and 105: runs 52933012751 and 52937559039. Both job logs show execution of scripts 096, 097, 098, 099, 100, 101, 102, 103, 104 and 105. Both artifacts contain ten JSON files covering 096–105. The 105 report is present in both artifacts and has 546 materials, 14,178 scalar derivations, 10,693 unique scalars, zero valid WIF inputs and an empty matches list.

## Important corrections

### 094 OCR status
The 161-token transcription is supported by OCR modes 4 and 11. Mode 3 has 160 tokens. The report correctly sets `all_modes_agree=false`; downstream use must retain this uncertainty and not claim unanimous OCR agreement.

### 095 status — corrected by dedicated execution evidence
The earlier statement below this heading that 095 was execution-unverified is superseded and withdrawn. The dedicated workflow was located on branch `codex/experiment-095-matrixsumlist-161-grid-20261231`, source commit `bdab54462e83043292133d9745abac846d1e12dc`. Workflow run `52851669872` completed successfully; job `163610584434` ran the matrixsumlist script and uploaded artifact `18281972364` (`experiment-095-matrixsumlist-report`, ZIP SHA-256 `4f6866ba2c1963c5743af11301e694618392329bdffd5bf3b8c4c633f1dcc69c`). The JSON report confirms 161 tokens, two layouts (7×23 and 23×7), conservation checks passed, and no raw row/column sum equals 479 or 484. Correct status: **executed, controls/conservation checks passed, bounded arithmetic census**. It does not test zeroing, reinsertion, modulo, decoding, cryptography, or Yin-Yang. See `AUDIT_ADDENDUM_2026-12-31_EXPERIMENT_095.md` for full evidence.

### 105 report/artifact metadata
The 105 JSON report omits its `experiment` field. The workflow uploads a multi-experiment bundle under the misleading artifact name `experiment-104-phase32-final-aes-report`, even though it includes 096–105, including the 105 JSON and 105 script execution. The two run artifacts contain identical inner report files but different ZIP hashes. Record 105 under its own experiment ID and do not attribute its scalar census to 104.

### 096 and 103 run attribution
Both 096 and 103 are executed in the 104/105 integrated suite. They have JSON results inside the suite artifact, but no separate dedicated workflow run was identified. Avoid presenting them as standalone CI runs.

## Interpretation limits

- The ten padding-valid events in 104 are not ten decryptions yielding meaningful text. The report has zero scalar observations and zero target hits.
- The 105 result is negative only for its 546 materials / 14,178 derivations / 10,693 unique scalar family. It does not exclude other constructions.
- The 479/479 totals in 102 are a property of the selected matrix/zeroing convention. They do not by themselves prove that the creator intended this exact mapping.
- No conclusion here proves the overall puzzle impossible or solved.

## ZIP SHA-256 values

| Artifact | SHA-256 |
|---|---|
| 18282055835 | `fb3d3195b1057ea51f272cd992363b4aca32e1cff1c175ad3d87e21c6077c096` |
| 18281916028 | `4454fc25c59ca9fb06ff1f0662134a9aff0bea17fe6ba25867193371a61005f0` |
| 18280079601 | `ec45e5c9de2130a1c593d84bdcb3822d2eebd2231b0d43467a3b4405af6a4ade` |
| 18281937227 | `1846cced6633c9b6d85417db66380e619269e40035fadd7d7d9af1ac8fdafe64` |
| 18282740987 | `debb94a3cded98858841d472484d189f87fe42b623d1e8d2307677241bb761c4` |
| 18282887582 | `7b408283cff7a65550c038e0eb1f926444029adf3663a2c425c54af14f3d5952` |
| 18283636580 | `ec73392c9fa3d2dda368aa6268e0a1e6d2248a808681e738d7e684f28ca59102` |
| 18282169432 | `b1090f075a9bb99d58ee5ef167a5d9ccd025aafdfa4189800e5a717d6e306f44` |
| 18284032703 | `ef6deba08b3c06ed9967105faacbe622373a2a880c07dff52480df2989aa05b6` |
| 18284545989 | `9d609b51bace62348ddf9e47a3cfe52fcc7619e1877e2bcff4a48483769237bb` |
| 18284747892 | `2daf266e506234322cbe56ba6913a4ae60a76c9bca48109700795bd4a6bd9f0f` |
| 18317475130 | `2806ae38bf4d38d4cad396c9189f205d911b5b1ad7bec628574602dcdf8189d8` |
| 18318253301 | `f7345bce3fa35c2cde3661206fa856ec104911e6b820f699062a00f710c17a8d` |

No new puzzle-solving tests were run in this audit. No PR was merged.
