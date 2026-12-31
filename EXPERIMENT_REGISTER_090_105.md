# GSMG.IO — Experiment register 090–105 (evidence audit)

**Audit date:** 2026-12-31  
**Branch:** `audit/experiment-integrity-2026-12-31`  
**Method:** Match Actions run/job, artifact identity, machine-readable JSON, controls, and stated interpretation limits. This is an evidence audit only; no puzzle-solving tests were launched by this audit.

## Evidence register

| ID | Evidence / run | Recorded result | Audit judgement |
|---|---|---|---|
| 090 — selector order carrier | Run 52849513107; job 163603306637; artifact 18282055835; JSON `p01_selector_order_carrier_report.json` | 6 materials × 3 forms × 6 blobs × 2 digests = 216 attempts; 0 padding-valid, 0 plaintext gates, 0 hits. Permutation bijection, Lehmer roundtrip and inverse-rank controls pass. | Executed, controls pass, bounded negative. Closes only the six enumerated selector-permutation forms, not rail interleaving or key-square geometry. |
| 091 — Bifid rail permutation | Run 52849927339; job 163604719331; artifact 18281916028 | 216 attempts; 0 padding-valid, 0 gates, 0 hits. Permutation bijective, inverse rank and Lehmer roundtrip pass. | Executed, controls pass, bounded negative. Applies only to the exact uint16-BE rail-permutation encodings and pinned blob/digest set. |
| 092 — Bifid square geometry | Run 52850259211; job 163605831763; artifact 18280079601 | 432 attempts; 2 padding-valid, 0 plaintext gates, 0 hits. Row/column permutation, inverse-rank and Lehmer controls pass. | Executed, controls pass, bounded negative. The two padding events are not successful decryptions. |
| 093 — padding event audit | Run 52850582430; job 163606917304; artifact 18281937227 | Repeated only the two pre-existing 092 padding events. Both fail sustained-printable/structured-text gates; gate_passes=0; one-byte mutation negative control. | Executed, controls pass. This is a forensic recheck of two events, not an expanded search. Padding validity alone is weak evidence. |
| 094 — hint 161 transcription | Run 52851325245; job 163609421633; artifact 18282740987 | OCR mode 3 returned 160 tokens; modes 4 and 11 returned the same 161-token consensus. Exactly one mode disagrees by count. | Executed transcription audit. **Do not call the transcription unanimous across all OCR modes.** The 161-token text is supported by two matching modes; mode 3 is a 160-token outlier. No matrix/Base32/bit operation is established by this report. |
| 095 — MatrixSumList 161 grid | PR workflow run 52851669872; job 163610584434; artifact 18281972364; artifact digest `4f6866ba2c1963c5743af11301e694618392329bdffd5bf3b8c4c633f1dcc69c` | Script executed successfully on merged PR test commit `0ddf62b728ef950012f4fdb4a2fb672d9b85d94b`; one JSON report, 1,369-byte ZIP. Two layouts, raw row/column sums; top5 total 2,721, byte total 22,734; all conservation/affine checks true; no row/column sum equals 479 or 484. | Executed / controls pass / bounded arithmetic census. **Not unverified.** The original “CI pending” header is stale. It tests only two row-major orientations and raw sums; it does not test zeroing, reinsertion, modulo, decoding, crypto, or Yin-Yang. |
| 096 — marker MatrixSumList | Run 52933012751 and rerun 52937559039; included in suite artifact 18317475130 / 18318253301 | Canonical 14×14 marker matrix; blue total 484 and yellow total 479, with the explicit zeroing alternatives recorded; matrix total 963. | Executed as part of integrated suite, not a standalone workflow. Primary-object hypothesis only; matrix construction is reproducible, but intended creator operation is not proven. |
| 097 — Chain4 reconstruction | Run 52853624454; job 163617213394; artifact 18282887582; also present in integrated suite artifacts | Reproduces 1,151-byte Chain4 plaintext and 35-block selector; 22 valid secp256k1 x-coordinates, 13 invalid. Controls pass. | Executed/reproduced. **Provenance caveat:** the XOR mask is secondary/community provenance, not creator-authenticated. This is not proof of intended point-operation schedule or target key. |
| 098 — Yin-Yang operation maps | Run 52854166810; job 163619045463; artifact 18283636580 | 24 declared and executed attempts; oracle self-check passes; 0 hits. | Executed, controls pass, bounded negative. Only four pair-preserving maps, stated filters and three operand choices were tested. |
| 099 — MatrixSumList passwords | Run 52854800230; job 163621196533; artifact 18282169432 | 73 materials; 730 attempts, 803 skipped; 0 plaintext gates, scalar checks or target hits. Controls pass. | Executed, controls pass, bounded negative. Only listed row/column, Yin-Yang and serialization forms with established C04 forms. |
| 100 — 14×14 MatrixSumList | Run 52855146669; job 163622380104; artifact 18284032703 | 150 materials; 1,500 attempts, 1,650 skipped; 0 gates/scalar checks/target hits. Controls pass. | Executed, controls pass, bounded negative. No modulo, arbitrary index, new KDF or custom cipher in scope. |
| 101 — Architect/Yin-Yang words | Run 52855791281; job 163624576497; artifact 18284545989 | 58 materials; 580 attempts, 638 skipped; 0 gates/scalar checks/target hits. Controls pass. | Executed, controls pass, bounded negative. Only the seven words before the two-door choice and listed first/last-letter/index readings. |
| 102 — 14×14 Architect/Yin-Yang | Run 52856805221; job 163628045417; artifact 18284747892 | 120 materials; 1,200 attempts, 1,320 skipped; 0 gates/scalar checks/target hits. Controls pass. Matrix uses blue-prime-5 zeroing, 23 active markers, blue total 479 and yellow total 479. | Executed, controls pass, bounded negative. The equal 479 totals are a structural feature of this explicit matrix convention, not evidence of a key by themselves. |
| 103 — 7×16 matrix | Integrated suite runs 52933012751 and 52937559039; artifact includes `p01_seven_by_sixteen_matrix_report.json` | Controls pass, including positive/negative controls and triangle identity. Tests the exact 28→16 XOR-triangle/Lucas reduction across seven canonical SHA-256 password digests. | Executed as an integrated helper, not a standalone run. Bounded to the listed 7×16 cell/row/column/pair operations and operand variants. |
| 104 — Phase 3.2 final AES | Runs 52933012751 and 52937559039; jobs 163880206112 and 163895385210; artifacts 18317475130 and 18318253301 | 1,443 materials; 4,841 attempted, 931 skipped; 10 padding-valid events; 0 scalar observations and 0 target hits. C04 controls, canonical seven-token Cosmic decrypt and B8 framing pass. | Executed twice in integrated suite, controls pass, bounded negative. Only exact final Phase 3.2 Salted__ blob and enumerated clue-derived materials; not arbitrary passwords/KDFs. |
| 105 — Yin-Yang 479 prize gate | Runs 52933012751 and 52937559039; same two suite artifacts; script is visibly executed in both logs | 546 materials; 14,178 scalar derivations; 10,693 unique scalars; 0 valid WIF inputs; matches=[]; no exact match in enumerated family. | Executed twice in integrated suite. **Metadata defect:** report JSON omits its `experiment` field, and the uploaded artifact is named `experiment-104-phase32-final-aes-report` despite containing the 105 report and script output. Do not misattribute the 105 result to 104. |

## Artifact identity and naming corrections

- 090 artifact SHA-256: `fb3d3195b1057ea51f272cd992363b4aca32e1cff1c175ad3d87e21c6077c096`
- 091: `4454fc25c59ca9fb06ff1f0662134a9aff0bea17fe6ba25867193371a61005f0`
- 092: `ec45e5c9de2130a1c593d84bdcb3822d2eebd2231b0d43467a3b4405af6a4ade`
- 093: `1846cced6633c9b6d85417db66380e619269e40035fadd7d7d9af1ac8fdafe64`
- 094: `debb94a3cded98858841d472484d189f87fe42b623d1e8d2307677241bb761c4`
- 097: `7b408283cff7a65550c038e0eb1f926444029adf3663a2c425c54af14f3d5952`
- 098: `ec73392c9fa3d2dda368aa6268e0a1e6d2248a808681e738d7e684f28ca59102`
- 099: `b1090f075a9bb99d58ee5ef167a5d9ccd025aafdfa4189800e5a717d6e306f44`
- 100: `ef6deba08b3c06ed9967105faacbe622373a2a880c07dff52480df2989aa05b6`
- 101 artifact SHA-256: `9d609b51bace62348ddf9e47a3cfe52fcc7619e1877e2bcff4a48483769237bb`\n- 102 artifact SHA-256: `2daf266e506234322cbe56ba6913a4ae60a76c9bca48109700795bd4a6bd9f0f`
- Run 52933012751 artifact SHA-256: `2806ae38bf4d38d4cad396c9189f205d911b5b1ad7bec628574602dcdf8189d8`\n- Run 52937559039 artifact SHA-256: `f7345bce3fa35c2cde3661206fa856ec104911e6b820f699062a00f710c17a8d`\n- Both 104/105 suite ZIPs contain the same 10 JSON files and identical inner file contents. They are separate uploads from two successful runs; the ZIP-level hashes differ.
- The artifact name `experiment-104-phase32-final-aes-report` is misleading because its upload path includes reports for 096–105, including 105.

## Audit conclusions

1. 090–093 are bounded, control-passing negative tests. 092's two padding events were correctly followed up by 093 and failed the structured plaintext gate.
2. 094 has a concrete OCR discrepancy: mode 3 is short by one token; modes 4 and 11 agree on 161.
3. 095 was located on branch `codex/experiment-095-matrixsumlist-161-grid-20261231` and did execute successfully in PR workflow run 52851669872. Its original `CI pending` report header is stale. The two raw layouts conserve the same total (2,721) and yield no exact 479/484 row/column sum. This closes only that bounded arithmetic census.
4. 096 and 103 are integrated into the 104/105 suite; do not represent them as standalone workflows.
5. 097's reconstruction is reproducible, but the XOR mask's secondary provenance remains a material limitation.
6. 098–102 are bounded negatives under their registered transformations; the equal 479 matrix totals in 102 are structural and not a prize-key result.
7. 104 produced ten padding-valid outputs but zero scalar observations and zero target hits. The report correctly limits the conclusion to its enumerated final AES family.
8. 105 tested 10,693 unique scalars from 546 materials and found no valid WIF input or exact target match in that family. Its report metadata and artifact naming need correction.
9. None of these results establish that the overall puzzle has no solution. They only close the declared families tested.
10. No puzzle-solving experiments were started by this audit, and no PR was merged.

## Next audit work

- Preserve the 095 run/artifact identity and append a dated correction to its stale report header.
- Add 094 OCR discrepancy and 105 metadata/artifact-name corrections as dated addenda on their source branches; preserve original history.
- Finish the 069–108 unified register and reconcile main/root documentation with verified status.
- Update Gmail only after the remaining discrepancies are resolved.
