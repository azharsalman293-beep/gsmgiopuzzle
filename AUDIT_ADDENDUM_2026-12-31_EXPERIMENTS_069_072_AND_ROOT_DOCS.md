# Audit addendum — Experiments 069–072 and root documentation (2026-12-31)

## 1. What the source files establish

All four experiment folders exist on the current main branch and contain their reports, code, outputs and SHA-256 snapshot manifests.

- **069:** The report explicitly says the original runner failed due to an import-path error and did not produce a report; a repaired run then completed. `verification.json` records 15 independent verifier controls, repository integrity PASS, and 2 repository tests PASS. The report documents 4,240 distinct replay materials with zero exact prize hits. This is a reproducible local-run record, not a GitHub Actions run identified by ID.
- **070:** `verification.json` records a local runtime timestamp (2026-10-13), 16,777,216 static map/order combinations, 33,544,418 serialized public-key checks, zero exact hits, eight planted witnesses PASS, 159 scalar-multiplication checkpoints per full run, six official BIP32 nodes and 3,000 wallet-chain comparisons with zero hits. It also records two repository tests PASS and an unrelated full-suite collection error. This is a local verification record.
- **071:** `verification.json` records a local runtime timestamp (2026-10-14), 96 direct AES readings, 1,638 primary-envelope decryptions, 70 bridge materials and 15 source/prime materials; zero exact hits and zero structured plaintexts. NIST AES and planted framing controls pass. Two repository tests pass. The initial malformed NIST fixture was corrected before production candidates were tested. This is a local verification record.
- **072:** `verification.json` records a local runtime timestamp (2026-10-14), 5,328 fresh materials, 95,904 primary-envelope attempt paths, zero exact hits and zero structured plaintexts. The order audit used 600,000 trials; after-Z conditional rows had 64 exceedances and reported Monte Carlo p≈0.00065. Selector and order controls pass; two repository tests pass. The report itself warns that the conditional model is specific and post-exploration. This is a local verification record.

## 2. CI provenance correction

The four experiment directories were later saved to main in commit `c46b4246c4e21b669bd756e5738f10bcb04f402c` (2026-10-14). GitHub Actions run lookup for that exact commit returned no push-event or pull-request-event workflow runs. No dedicated workflow run IDs or Actions artifacts were found for 069–072 in this audit.

Therefore: the reports and verification JSON support **local execution/reproduction claims**, but they do not support calling these four experiments GitHub Actions/CI-verified. Do not backfill invented run IDs or infer CI execution from a successful local verification file. The underlying scripts, result files and hashes remain valid evidence of what the reports say was run, subject to normal reproducibility.

## 3. Root documentation status

The current main branch root docs (`README.md`, `FULL_SUMMARY.md`, `FINAL_SOLUTION.md`, `INVESTIGATION_PROGRAM.md`, and `experiments/README.md`) still identify 072 (2026-10-14) as the latest continuation. They do not summarize 073–108 or the corrections now recorded in the audit branch. `ATTEMPT_LOG.md` does not exist at the main-branch root; do not claim it was merely missed in the listing. `FULL_SUMMARY.md` describes itself as a consolidation of a fixed eight-file scope, so it is not a complete master log.

These root documents should be reconciled only after the evidence register is stable. Preserve historical snapshots and append corrections rather than silently rewriting the original experiment reports.

## 4. Experiments 084–086

No matching experiment folders appear in the main-branch `experiments/` listing. GitHub branch searches for `084`, `085`, `086`, and `experiment-084/085/086` returned no branches. Correct status remains **not located in the repository inventory searched**. This is not proof that no such work ever existed outside the repository.

## 5. PR #17

PR #17 remains `open`, `merged=false`, `merged_at=null`, head `fix/experiment-104-cosmic-control-id-20261231` at `32e203dac18757bddc4af97d6e23cfed1f75aff8`, base `main`. The API response includes a non-null `merge_commit_sha` field despite the explicit unmerged state; do not treat that field alone as proof of merge. No merge action was taken.

## 6. Overall correction

1. Experiments 069–072 have substantive local execution records and reproducibility assets, but no verified GitHub Actions provenance was found for their saved main-branch commit.
2. The strongest unresolved question remains the primary-source-supported position-dependent operation joining the original paired source and residual order. The order statistic is not a plaintext or key.
3. The 479/472 boundary relation remains a fitted structural pointer, not an established creator instruction.
4. No exact private key match to either funded prize address is established.
5. No new puzzle-solving test was launched during this audit.