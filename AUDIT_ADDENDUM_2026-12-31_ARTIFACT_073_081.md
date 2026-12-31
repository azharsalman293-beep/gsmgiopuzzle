# Audit addendum — direct artifact inspection (2026-12-31)

This addendum records direct inspection of the ZIP artifact from workflow run 52941349703, not just the console summary.

## Artifact identity

- Run: 52941349703
- Job: 163908101757
- Artifact ID: 18320690831
- Artifact name: `experiment-073-074-075-076-077-078-079-080-081-results.zip`
- Files inside: 88 JSON reports
- ZIP size: 575,689 bytes
- SHA-256: `7e1a62e312af875bd2ef66705a3025436cf0a5590a54179dc1b77bc135b0c062`

## JSON checks that change or strengthen the audit

1. **073 A10:** JSON confirms all 3 known vectors passed, 8 scripts scanned, 0 banned-token files, and 8/8 scripts include both prize targets. The k=2 compressed case is explicitly a pubkey-x check with no expected address; B01 separately cross-checks its pubkey/address derivation. Therefore the A10 pass is not the cause of the workflow failure.
2. **079 G09:** JSON confirms P2 failed: the supposedly odd-only planted leave-one-out test flagged all 16 rows, not only odd rows. G10 census is INCOMPLETE. The original odd-row inference is invalidated by the control design.
3. **080 H03:** JSON confirms the planted cell control expected exactly (column 9, odd), but observed zero carrying cells; A1=False. N1/N2 negatives and arithmetic fixtures passed, but that does not repair the failed positive control.
4. **080 H09:** JSON confirms 8/10 asserted pairs passed; both PLANT-X assertions failed. The plant-C row and contrast controls passed, as did the negative controls. H10 is INCOMPLETE because the census requires all present controls to pass.
5. **080 H10:** the guard itself passed, all nine H reports were present, but the census verdict is INCOMPLETE. This is not a missing-file issue; it is a failed-controls issue.
6. **081 J05:** JSON confirms D=0 and verdict YES, but its construction compares the relative order of a parent list and a child subset after sorting both by the same (value, original-index) key. Restriction of a sorted order preserves relative order by definition. Its null calibration therefore does not convert this tautology into independent evidence.
7. **081 J06:** JSON confirms LEAD91 p=0.42026 and suffix472 p=0.01490. The preregistered signal threshold is p≤0.001, so neither qualifies. Controls passed.
8. **081 J10:** JSON confirms 9/9 reports present, guard verdict PASS, pinned J01 attempts=288 and J04 attempts=432 matched, and census verdict COMPLETE. This directly corrects the stale “AWAITING CI” header in the original 081 report.

## Final interpretation for this batch

- 081 did execute and its census is complete. The report header is stale.
- A complete census means all registered reports/counts/controls met the census contract; it does not mean a prize key was found.
- 079 and 080 remain control-limited. Their census verdicts are INCOMPLETE, and positive-control failures prevent the affected structural claims from being promoted.
- Run 52941349703 is correctly marked **FAILED overall** because phase 1 returned exit code 1. Phase 2 completed and uploaded a usable artifact; per-experiment results must be read individually.
- No new puzzle-solving tests were run during this audit.
