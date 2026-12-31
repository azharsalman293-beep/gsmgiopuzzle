# GSMG.IO — Canonical experiment register (audit pass 1)

**Audit date:** 2026-12-31  
**Branch:** `audit/experiment-integrity-2026-12-31`  
**Scope in this pass:** Experiments 069–081. This register separates report claims, executed probes, CI controls, and puzzle conclusions. It does not attempt to solve the puzzle.

## Status vocabulary

- **Executed / negative (bounded):** registered test ran; no accepted output or prize-address hit in its declared scope.
- **Executed / structural:** reproducible structural observation, not a key or proof of creator intent.
- **Partial / controls failed:** one or more required positive controls or census checks failed; conclusions depending on them are downgraded.
- **Executed / controls complete:** probe and census controls completed; does not mean puzzle solved.
- **Report-only / evidence incomplete:** report/script exists but exact execution evidence is not established in this audit.
- **Historical / source-backed:** files and reproducibility material exist; no current dedicated CI run was independently tied to the historical experiment in this pass.

## Register

| ID | Topic | Files / primary evidence | Execution evidence | Audit status | What can safely be concluded |
|---|---|---|---|---|---|
| 069 | Prime balance / Architect anchor | `experiments/069-prime-balance-2026-10-13/REPORT.md`, `report.json`, `verification.json`, pixel/spiral and oracle scripts, source snapshot hashes | Historical report and local reproducibility records; dedicated Actions run ID not independently tied in this pass | Historical / source-backed | Blue sum 484, yellow sum 479, and Architect offset 479 → PRIVATEKEY are reproducible under declared conventions. This is a structural pointer, not a private key or proof of creator intent. Null rates are conditional and post-hoc, not global significance. |
| 070 | Binary partitions / SHA-KMODEST | `experiments/070-binary-partitions-2026-10-13/REPORT.md`, scripts, partition logs, controls, snapshot hashes | Historical report and committed outputs; dedicated Actions run ID not independently tied in this pass | Historical / source-backed; bounded negative | BTCSEED and reversed-even SHAKMODEST are computed strings under the fixed Bifid construction. The 2^23 static mapping family and listed continuations found no exact target hit. Exhaustion applies only to the explicitly enumerated families, not all possible cryptographic operations. |
| 071 | Endpoint instructions / 91-472-479 | `experiments/071-endpoint-instructions-2026-10-14/REPORT.md`, endpoint/bridge/source scripts and JSON reports | Historical report and committed outputs; dedicated Actions run ID not independently tied in this pass | Historical / source-backed; bounded negative | The 91/472/479 boundary relation is reproducible, but the chosen cut and its meaning remain unconfirmed. The registered 96 + 70 + 15 continuation families found no exact hit or structured plaintext. |
| 072 | Prime-bit selector / order signal | `experiments/072-prime-bit-selector-2026-10-14/REPORT.md`, selector/order scripts and JSON reports | Historical report and committed outputs; dedicated Actions run ID not independently tied in this pass | Historical / structural | The order statistic is a reproducible signal under its registered construction/null. It is not itself a decoder, password, or private key. |
| 073 | Positional decoder batch | `experiments/073-positional-decoder-2026-11-29/` reports, scripts, hypotheses and results | CI run **52941349703**, job **163908101757**, artifact **18320690831**; A10 passed 3/3 vectors and scanned 8 scripts, 8/8 both-targets scripts | Executed / bounded negative; oracle fixture correction required | A10 passed in this run. The later B01 cross-check identifies the embedded A10 k=2 compressed known-vector fixture as defective, not the oracle implementation. Do not attribute the general CI failure to A10. |
| 074 | Oracle recheck / prime reinsertion | `experiments/074-oracle-recheck-2026-11-29/` | Same CI run/artifact as 073–081; B01/B02 and B03–B10 logs; B10 controls and census COMPLETE | Executed / controls complete; bounded negative | Oracle cross-check passed against stdlib for k=1..10. Registered rechecks and bounded continuation families report zero prize hits. |
| 075 | Digit streams / blob families | `experiments/075-digitstream-blobs-2026-11-29/` | Same CI run/artifact; C04/C05/C06 and C09/C10 logs; C10 guard PASS, census COMPLETE | Executed / controls complete; bounded negative | Declared decrypt/positional families produced zero gate passes/hits; one padding event occurred in C06 without a plaintext gate. Padding is not evidence of a valid decode. |
| 076 | Order signal / stream relations | `experiments/076-order-signal-2026-11-29/` | Same CI run/artifact; D10 guard PASS, census COMPLETE | Executed / controls complete; structural | The order signal is retained as a structural result. It does not identify a key; downstream interpretations remain separate hypotheses. |
| 077 | Restricted decoder | `experiments/077-restricted-decoder-2026-11-30/` | Same CI run/artifact; E10 guard PASS, census COMPLETE | Executed / controls complete; bounded negative | Registered restricted decoder readings did not produce a prize hit. This closes only the tested material/reading families. |
| 078 | Parity residues / cell census | `experiments/078-parity-residues-2026-11-30/` | Same CI run/artifact; F10 guard PASS, census COMPLETE. Later positive-control repairs in 080 did not validate cell-localisation | Partial / claims downgraded | U1/U2 are reproducible under their declared models; U3/U4 remain unverifiable. Cell-level localisation must not be treated as established because 080's cell positive control failed. |
| 079 | Odd-row stream | `experiments/079-odd-row-stream-2026-11-30/` | Same CI run/artifact; G09 P2=False, G10 guard PASS but census INCOMPLETE | Partial / control failure; odd-row framing closed | The distributed plant does not validate odd-row framing: G09's positive-control assertion failed and G10 census is incomplete. Later repaired-control results do not revive the odd-row claim. |
| 080 | Controls repair | `experiments/080-controls-repair-2026-12-02/` | Same CI run/artifact; H09 asserted pairs 8/10, H03 A1=False, H10 guard PASS but census INCOMPLETE | Partial / controls failed | H02 concentrated plant passed; H03 cell plant failed exact-cell assertion; H09 meta-control failed; H10 census incomplete. Cell-localisation claims from 078 remain downgraded. This is a control/instrument failure, not evidence that the puzzle contains no cell signal. |
| 081 | Order as carrier | `experiments/081-order-as-carrier-2026-12-06/` | Same CI run/artifact; J01–J09 ran; J10 guard PASS and census COMPLETE | Executed / controls complete; bounded negative with one tautological result | J01–J09 ran with controls. J05 D=0 is tautological because sorting a subset by the same (value, original-index) key preserves the parent relative order; do not count it as independent evidence. J06 found no signal at the registered threshold on LEAD91 (p=0.42026) or suffix472 (p=0.01490; threshold ≤0.001). J10 completed the guard/census. No gate passes or prize hits were reported. |

## Exact CI record for 073–081

- Workflow run: [52941349703](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/52941349703)
- Job: 163908101757
- Checked-out commit: `e9a0067a1d1ab3442120d5afc2bc2d19a072c294` (audit branch)
- Artifact: [18320690831](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/52941349703/artifacts/18320690831)
- Repository tests: PASS.
- Phase 1: FAILED because at least one probe assertion failed; this does not mean all probes failed.
- Phase 2: completed successfully as a workflow step.
- Artifact upload: 88 JSON files, 575,689 bytes.
- A10: PASS (3/3 vectors; 8 scripts scanned; 8/8 both-targets scripts).
- B10, C10, D10, E10, F10: guard PASS and census COMPLETE.
- G10: guard PASS, census INCOMPLETE.
- H10: guard PASS, census INCOMPLETE.
- J10: guard PASS, census COMPLETE.
- G09: P2=False, all_pass=False.
- H03: A1=False, all_pass=False.
- H09: asserted pairs 8/10, all_pass=False.
- J05: YES / D=0, but this is a construction tautology and must not be used as independent evidence.

The run itself has overall conclusion **failure** because phase 1 returned nonzero. The successful phase-2 step and uploaded artifact still provide valid per-probe evidence; do not label the whole workflow green.

## Corrections to stale report language

1. Experiment 081's header “WRITTEN, AWAITING CI” is stale. Its J probes and J10 census are present in run 52941349703. Amend the report by dated addendum, not by rewriting the historical batch log.
2. Experiments 079 and 080 cannot be marked simply “complete”: their G10/H10 census results are INCOMPLETE, and G09/H03/H09 positive-control failures limit the claims.
3. Experiment 073 A10 must not be blamed for run 52941349703 failing; A10 passed. The failure attribution is to the other failing probe assertions (including G09, H03, H09).
4. Experiment 081 J05 D=0 must be tagged tautological, not independent confirmation.
5. Experiments 069–072 have committed reports and supporting files, but this audit pass has not tied each one to an exact dedicated Actions run ID. Keep that evidence distinction explicit.

## Next audit tasks (still no puzzle solving)

- Retrieve and inspect the 88-file artifact for machine-readable JSON confirmation and preserve its digest.
- Inspect 069–072 source files and provenance manifests more deeply; locate original CI run/artifact IDs if they exist.
- Audit 073–081 report text against actual JSON artifacts, then append corrections for stale headers/claims.
- Continue with 090–105 focused workflows and their artifacts, then consolidate the entire 069–108 register.
- Do not merge PR #17 or start new puzzle-solving tests during this audit phase.
