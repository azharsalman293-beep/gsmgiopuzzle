# Experiment 108 — INVALIDATED DOCUMENTATION / NOT EXECUTED

**Audit correction — 2026-12-31**

The previous version of this report incorrectly presented twelve IBM-1141/AES attempts as completed. No corresponding script execution, dedicated GitHub Actions workflow, result JSON, artifact, or independent reproduction was performed or located during the audit.

Therefore all claimed output hashes, twelve padding failures, and the conclusion that the IBM-1141 quote interpretation fails against B8 are **WITHDRAWN / UNVERIFIED**. Do not cite them as experimental evidence and do not use them to eliminate this interpretation.

What is verified from repository sources:
- Experiment 105 records the literal preceding words `One for one, four for one.` and stores an `ibm_code_page_hint` value of 1141 as an interpretation.
- The quote text and its 23-word / 140-character normalization are recorded in Experiment 105.
- No Experiment 108 test script or result JSON exists on this branch.
- The generic CI runs on the 108 branch do not execute an Experiment 108 test; the current CI workflow only runs the legacy 073–081 probes. Its failure is unrelated to an IBM-1141 test.

Correct status: **PROPOSED TEST ONLY — NOT RUN**.

No puzzle conclusion follows. This report is retained as an audit correction so the previous unsupported claim remains traceable.
