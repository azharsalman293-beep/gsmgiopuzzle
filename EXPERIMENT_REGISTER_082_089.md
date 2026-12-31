# GSMG.IO — Experiment audit register 082–089

**Audit date:** 2026-12-31  
**Branch:** `audit/experiment-integrity-2026-12-31`  
**Scope:** Evidence verification, not puzzle solving.

## Register

| ID | Source / execution evidence | Audit status | Findings and limits |
|---|---|---|---|
| 082 — Cut relation map | Source branch `codex/experiment-082-restriction-map-20261230`; script `k01_cut_relation_map.py`; CI runs 52924614663 and 52924770468; artifact 18312463854 / 18313491779. K01 JSON exists in both. | Executed; controls passed; interpretation invalid as independent signal | All three comparisons return D=0: full256→after_SHA_header, full256→after_Z, and after_SHA_header→after_Z. But each child is formed by deleting parent items while preserving original indices, then sorting both with the same stable key (value, original index). Relative order preservation is guaranteed by construction. The report's Monte Carlo p=0.0 is also improperly reported without add-one correction, but the more fundamental problem is that the statistic is tautological. Do not count as evidence of hidden order encoding. |
| 083 — Bifid pair provenance / 10–49 boundaries | Source branch `codex/experiment-083-bifid-pairing-20261231`; `REPORT.md`, `CONTINUE.md`, `reproduce.py`. The general CI run 52924770468 executed K01 but did not execute `reproduce.py` or a 083-specific script. No dedicated 083 workflow/artifact found. | Primary reconstruction script exists; report's bounded 1:4 negative claim is unverified | The script reconstructs the Bifid pairing, first ten odd-rail symbols, 49-pair prefix, and the two 236-character suffix halves. It does **not** implement the reported 1:4 prime-weighted group test. The report says that family was tested and negative, but the committed reproduction script does not do it, and no run/artifact was tied to that claim. Retain the structural reconstruction as a code-backed hypothesis; downgrade the 1:4 negative claim to report-only/unverified. |
| 084 | No experiment folder or branch-specific evidence located in the examined repository branch inventory. | Not located | Do not treat as executed or completed. |
| 085 | No experiment folder or branch-specific evidence located in the examined repository branch inventory. | Not located | Do not treat as executed or completed. |
| 086 | No experiment folder or branch-specific evidence located in the examined repository branch inventory. | Not located | Do not treat as executed or completed. |
| 087 — Bifid source-order provenance | Source branch `codex/experiment-088-prime-residue-source-order-20261231`; script `p01_source_order_provenance.py`; CI run 52846017703, job 163591421118; artifact 18280601913. Log shows PROBE_EXIT rc=0; JSON status REPRODUCTION_PASS. | Executed; controls passed; nominal associations require caution | Reproduced payload/selector against 072 and passed the chi-square fixture. Raw conditional p-values include post-Bifid payload full256 p≈0.00050 and after_Z p≈0.00070; payload-square-cell p-values are also small. However payload symbol and payload square-cell index are a deterministic one-to-one representation of the same feature, not independent replications. The report tests multiple measurements without a family-wise max-statistic correction; therefore the small p-values are nominal/exploratory. Source rail B p≈0.054 (full256) and ≈0.077 (after_Z), not a strong independent signal. No plaintext/key claim. |
| 088 — Prime-residue source-order | Same branch; script `p01_prime_residue.py`; CI run 52846017703, job 163591421118; artifact 18280601913; JSON status REPRODUCTION_PASS. | Executed; controls passed; no corrected signal | Exactly 24 comparisons across moduli 2,3,5,7 and three features for full256/after_Z, with 10,000 conditional shuffles and family-wise max-statistic p-values. Every family-wise p-value is high (minimum about 0.738; most near 1). The fixed prime-residue model found no meaningful corrected position association. This does not exclude other clue-grounded operations. |
| 089 — CI probe exit attribution | Branch `codex/experiment-089-ci-probe-exit-attribution-20261231`; no `experiments/089` directory exists at branch tip. CI runs 52848028708 and 52849121980 are generic repository CI runs, not a dedicated 089 experiment. | CI/infrastructure audit only; not a puzzle experiment | Logs show 082, 087, and 088 probes were individually invoked with exit code 0 in the relevant run; overall CI still failed because unrelated legacy probe/control assertions failed. Do not list 089 as a cryptanalytic experiment or interpret overall CI failure as failure of 087/088. |

## Important corrections

1. **082:** the D=0 relation is a construction tautology. Its Monte Carlo `p_value=0.0` must not be treated as evidence. Even with add-one correction, the null is not a remedy for a tautological observed statistic.
2. **083:** the report overstates execution evidence. The committed `reproduce.py` only reconstructs the source pairing and boundaries; it does not execute the claimed bounded 1:4 prime-weighted negative test. No matching workflow result was found.
3. **087:** the nominal small p-values are not independent because post-Bifid payload symbol and payload square-cell index encode the same value. The registered measurements are multiple comparisons without a family-wise correction.
4. **088:** the more explicitly bounded prime-residue test applies a family-wise max-statistic correction; it does not support the prime-modulus positional signal hypothesis.
5. **089:** branch name and generic CI run must not be mistaken for an experiment folder/run.

## Exact artifact digest

Artifact 18280601913 ZIP SHA-256: `449421b20163ff08dd68bcdf2850236ce1bf34e9382a022988a1b17a35ca952b`.

The archive contains:
- `082-restriction-map-2026-12-30/results/k01_cut_relation_map_report.json`
- `087-bifid-source-order-provenance-2026-12-31/results/p01_source_order_provenance_report.json`
- `088-prime-residue-source-order-2026-12-31/results/p01_prime_residue_report.json`
alongside the legacy 073–081 result set.

No new puzzle-solving tests were launched during this audit. No PR was merged.
