# GSMG.IO — Master experiment status index (069–109)

**Audit date:** 2027-01-01  
**Audit branch:** audit/experiment-integrity-2026-12-31  
**Purpose:** Single navigation index to evidence-backed experiment records. This index distinguishes executed tests from reports, protocols, and invalidated claims. It is not a puzzle solution.

## Status key

- **Historical / source-backed:** reports and source files exist; exact dedicated CI run was not tied in the audit.
- **Executed / bounded negative:** run and output verified; no positive result within declared scope.
- **Executed / structural only:** reproducible structural output, not a key or proof of intent.
- **Partial / controls failed:** control or census failure prevents promotion of affected claims.
- **Report-only / unverified:** a report claims execution but no matching execution evidence was found.
- **Protocol only:** proposed test; no execution result.
- **Withdrawn / not run:** prior claimed result explicitly invalidated.

## Master register

| Experiment | Topic | Current audit status | Main finding / caution |
|---|---|---|---|
| 069 | Prime balance / Architect anchor | Local run recorded; no GitHub Actions run found | 484 blue, 479 yellow, and offset 479→PRIVATEKEY are structural clues/pointers, not a private key. Repaired local run and 15 controls; no CI run ID/artifact identified. |
| 070 | Binary partitions / SHA-KMODEST | Local verification recorded; no GitHub Actions run found | 16,777,216 static map/order combinations and 3,000 wallet-chain comparisons; no exact hit. Local controls pass; not exhaustive of all possible cryptographic constructions. |
| 071 | Endpoint instructions / 91-472-479 | Local verification recorded; no GitHub Actions run found | Boundary relation reproducible; 96 AES readings, 70 bridge materials and 15 source/prime materials negative; meaning/cut rule not confirmed. |
| 072 | Prime-bit selector / order signal | Local verification recorded; no GitHub Actions run found | 5,328 materials negative; conditional order statistic p≈0.00065 under the declared model; not a decoder or key. |
| 073 | Positional decoder batch | Executed / bounded negative | A10 passed 3/3 vectors; do not attribute general CI failure to A10. |
| 074 | Oracle recheck | Executed / controls complete | Oracle cross-check passed; declared rechecks produced no prize hit. |
| 075 | Digit streams / blob families | Executed / controls complete; bounded negative | One padding event did not pass plaintext gate; padding is not valid decryption. |
| 076 | Order signal / stream relations | Executed / structural | Signal remains a statistical/structural observation, not a key. |
| 077 | Restricted decoder | Executed / controls complete; bounded negative | Registered restricted readings did not yield prize hit. |
| 078 | Parity residues / cell census | Partial / claims downgraded | U1/U2 reproducible; U3/U4 unverifiable; cell-localization claims downgraded due failed later positive control. |
| 079 | Odd-row stream | Partial / controls failed | G09 positive control failed; G10 census incomplete. Odd-row framing not validated. |
| 080 | Controls repair | Partial / controls failed | H03 cell positive control failed; H09 8/10; H10 census incomplete. |
| 081 | Order as carrier | Executed / controls complete, but J05 tautological | J10 census complete; J05 D=0 is construction-tautological, not independent evidence. |
| 082 | Cut relation map | Executed / structural tautology | K01 D=0 in all three relations is guaranteed by stable sorting then restricting the parent set. Monte Carlo p=0.0 is not valid evidence. |
| 083 | Bifid pair provenance / boundaries | Structural reconstruction code; one claim unverified | reproduce.py reconstructs pairing and 236+236 spans, but does not execute the reported 1:4 prime-weighted negative test. |
| 084 | — | Not located | No experiment folder/branch evidence found in examined repository inventory. |
| 085 | — | Not located | No experiment folder/branch evidence found in examined repository inventory. |
| 086 | — | Not located | No experiment folder/branch evidence found in examined repository inventory. |
| 087 | Bifid source-order provenance | Executed / exploratory | Nominal low p-values for post-Bifid payload; payload symbol and payload-cell index are the same feature encoded twice; no family-wise correction across measurements. |
| 088 | Prime-residue source-order | Executed / no corrected signal | 24 comparisons; 10,000 conditional trials; family-wise max-statistic p-values high (minimum ≈0.738). |
| 089 | CI probe exit attribution | CI/infrastructure audit only | Branch has no experiment-089 folder; generic CI runs are not a separate cryptanalytic test. |
| 090 | Selector order carrier | Executed / bounded negative | 216 attempts; zero padding-valid/gates/hits; controls pass. |
| 091 | Bifid rail permutation | Executed / bounded negative | 216 attempts; zero padding-valid/gates/hits; controls pass. |
| 092 | Bifid square geometry | Executed / bounded negative | 432 attempts; two padding events; zero plaintext gates/hits. |
| 093 | Padding event audit | Executed / forensic recheck | Both 092 events failed sustained-printable/structured-text gates. |
| 094 | Hint 161 transcription | Executed / OCR discrepancy | OCR mode 3 returned 160 tokens; modes 4 and 11 agreed on 161. Not unanimous across all modes. |
| 095 | MatrixSumList 161 grid | Executed / bounded arithmetic census | CI run 52851669872 and artifact 18281972364 verified; two raw layouts, no 479/484 row/column sums. Old CI-pending header corrected. |
| 096 | Marker MatrixSumList | Executed in integrated 104/105 suite | Matrix total 963; blue 484/yellow 479 under explicit conventions; creator-intended operation not proven. |
| 097 | Chain4 reconstruction | Executed / reproducible, provenance-limited | 1,151-byte plaintext reconstruction; XOR mask is secondary/community provenance, not creator-authenticated. |
| 098 | Yin-Yang operation maps | Executed / bounded negative | 24 attempts; controls pass; zero hits. |
| 099 | MatrixSumList passwords | Executed / bounded negative | 73 materials, 730 attempts; zero gates/scalar checks/target hits. |
| 100 | 14×14 MatrixSumList | Executed / bounded negative | 150 materials, 1,500 attempts; zero gates/scalar checks/target hits. |
| 101 | Architect/Yin-Yang words | Executed / bounded negative | 58 materials, 580 attempts; zero gates/scalar checks/target hits. |
| 102 | 14×14 Architect/Yin-Yang | Executed / bounded negative | 120 materials, 1,200 attempts; equal 479 totals under selected zeroing convention; structural only. |
| 103 | 7×16 matrix | Executed in integrated 104/105 suite | Exact registered matrix/XOR-triangle/Lucas reduction; controls pass; bounded to listed operations. |
| 104 | Phase 3.2 final AES | Executed twice / bounded negative | 4,841 attempts, 10 padding-valid events, zero scalar observations and zero target hits. |
| 105 | Yin-Yang 479 prize gate | Executed twice / bounded negative | 10,693 unique scalars; zero valid WIF inputs and no target match in declared family. JSON metadata/artifact naming defect documented. |
| 106 | Primary-source positional-operation audit | Protocol only | No script/result/CI run. Do not describe as executed. |
| 107 | Phase 3.2 carried-code audit | Withdrawn / not run | Previous seven-attempt/padding-failure claims withdrawn; no script/result/workflow. |
| 108 | IBM-1141 quote audit | Withdrawn / not run | Previous twelve-attempt/padding-failure claims withdrawn; no script/result/workflow. |
| 109 | Prime-stride source-character zeroing | Executed / bounded negative | Dedicated Actions runs 53045797599, 53045989240, and 53046062597 all pass; 24 preregistered cases, 20 even-length eligible, zero equal-half events; minimum difference 4. Distinct from 088 residue association and 074/B08 value/literal-position zeroing. |

## Detailed evidence files

- [Base audit report](AUDIT_2026-12-31.md)
- [Register 069–081](EXPERIMENT_REGISTER_069_081.md)
- [Artifact addendum 073–081](AUDIT_ADDENDUM_2026-12-31_ARTIFACT_073_081.md)
- [Register 082–089](EXPERIMENT_REGISTER_082_089.md)
- [Register 090–105](EXPERIMENT_REGISTER_090_105.md)
- [Artifact addendum 090–105](AUDIT_ADDENDUM_2026-12-31_ARTIFACT_090_105.md)
- [Experiment 095 correction](AUDIT_ADDENDUM_2026-12-31_EXPERIMENT_095.md)
- [Register 106–108](EXPERIMENT_REGISTER_106_108.md)
- [069–072 and root-doc provenance addendum](AUDIT_ADDENDUM_2026-12-31_EXPERIMENTS_069_072_AND_ROOT_DOCS.md)

## Cross-cutting conclusions

1. Several prior results were overstated: 081's stale pending header, 082's tautological D=0, 083's unsupported 1:4 negative claim, 094's OCR unanimity, 095's stale pending header, and 107/108's withdrawn tests.
2. Positive-control failures in 079/080 limit those experiments; do not use their outputs as validated evidence for odd-row or cell-localization claims.
3. Statistical p-values must be interpreted under the exact conditional null and multiplicity structure. In particular, 087's nominal p-values are exploratory and 088's family-wise corrected results do not support the prime-residue hypothesis.
4. A padding-valid event, structural pointer, statistical signal, or valid scalar is not a solution.
5. The verified negative results only close their preregistered families. They do not prove the puzzle impossible.
6. No verified private key matches the funded prize address. No puzzle-solving tests were launched during this audit phase, and no PR was merged.

## Remaining audit work

- Do not label 069–072 as CI-verified: their saved verification files document local runs, and no GitHub Actions run for the saved main commit was found. Preserve this distinction in every future summary.
- Reconcile the master register with root-level project docs (README.md, FULL_SUMMARY.md, FINAL_SOLUTION.md, INVESTIGATION_PROGRAM.md, ATTEMPT_LOG.md) using dated status corrections without rewriting historical evidence.
- Locate any external source for experiments 084–086 if the project archive contains them; otherwise keep them not located.
- Decide whether 083's 1:4 family is worth reconstructing as a new, preregistered test only after verifying its exact intended operation from primary wording. Do not silently promote the old unsupported claim.
- Keep PR #17 open/unmerged unless the user explicitly directs otherwise.

## Continuation update — Experiment 109 (2027-01-01)

- Branch: `codex/experiment-109-prime-stride-zeroing-20270101`.
- Dedicated Actions runs 53045797599/job 164255982815, 53045989240/job 164256638727, and 53046062597/job 164256877893 all succeeded. Third run artifact 18361479826 (ZIP SHA-256 `d107c1a5c4cf4e45d5c423f24f78569cc70fc7fce1c4677d02f3965b63f4e8c4`).
- Fixed source-pair strides 2/3/5/7 were used to delete or replace with `0` characters in original TAIL570 rail A, rail B, or both. All 24 cases and source/order/unit controls passed.
- Twenty outputs were eligible for equal-half A1Z26 comparison; four odd-length deletions were ineligible. No balance event occurred. Minimum absolute half-sum difference was 4 (stride 5, A rail, zero replacement; sums 1390 and 1386).
- Verdict: bounded negative for periodic one-based prime-stride zeroing under the declared rules. No plaintext, key, author-intent, or prize inference.
- The independent legacy CI workflow on the same branch is tracked separately; it must not be conflated with the dedicated Experiment 109 success.
