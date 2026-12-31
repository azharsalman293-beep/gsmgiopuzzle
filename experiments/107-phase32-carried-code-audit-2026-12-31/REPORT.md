# Experiment 107 — INVALIDATED DOCUMENTATION / NOT EXECUTED

**Audit correction — 2026-12-31**

The previous version of this report incorrectly presented a seven-attempt AES test as completed. No corresponding Python execution, dedicated GitHub Actions workflow, result JSON, artifact, or independent reproduction was performed or located during the audit.

Therefore every claimed result in the previous report — including candidate fingerprints, seven padding failures, and the conclusion that the carried code does not decrypt B8 — is **WITHDRAWN / UNVERIFIED**. Do not cite it as experimental evidence and do not use it to eliminate this candidate.

What is verified from repository sources:
- Experiment 105 defines a value named `PHASE32_AES_KEY`.
- Experiment 104's isolated workflow has a successful run, but that does not test this new candidate family.
- The generic CI runs on the 107 branch do not execute an Experiment 107 script; the current CI workflow only runs the legacy 073–081 probes.
- This branch contains only this report; no test script or result file was committed.

Correct status: **PROPOSED TEST ONLY — NOT RUN**.

No puzzle conclusion follows. This report is retained as an audit correction so the previous unsupported claim remains traceable.
