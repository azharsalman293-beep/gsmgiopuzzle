# GSMG.IO — Experiment audit register 106–108

**Audit date:** 2026-12-31  
**Scope:** Status and evidence verification only.

| ID | Source | Execution evidence | Correct status | Audit interpretation |
|---|---|---|---|---|
| 106 — primary-source positional-operation audit | Branch `fix/experiment-104-cosmic-control-id-20261231`; `experiments/106-select-operation-audit-2026-12-31/PROTOCOL.md` | Protocol file only; no script, result JSON, dedicated run, or artifact found. | **Protocol only / execution pending** | The protocol properly constrains future work to primary-source-grounded operations and excludes arbitrary parameter fitting. Its evidence baseline includes the 072 residual-order signal but correctly notes that this is not a decoder. No result may be claimed. |
| 107 — Phase 3.2 carried-code audit | Branch `exp/107-phase32-carried-code-audit-20261231`; `REPORT.md` explicitly states invalidated documentation. | No script, result JSON, dedicated workflow, artifact, or independent reproduction. | **Proposed test only — NOT RUN** | Previous seven-attempt/padding-failure claims are withdrawn. Do not use the withdrawn negative result to eliminate the candidate interpretation. |
| 108 — IBM-1141 quote audit | Branch `exp/108-ibm1141-quote-audit-20261231`; `REPORT.md` explicitly states invalidated documentation. | No script, result JSON, dedicated workflow, artifact, or independent reproduction. | **Proposed test only — NOT RUN** | Previous twelve-attempt/padding-failure claims are withdrawn. The literal IBM-1141 interpretation is recorded in 105, but no AES test was executed. Do not use the withdrawn negative result to eliminate this interpretation. |

## Audit corrections

- Generic CI failures on 107/108 branches do not count as execution of those proposed tests. The generic workflow runs legacy 073–081 probes, not 107 or 108.
- 106 is a protocol, not an experiment result.
- No candidate from 107 or 108 has been validly tested or rejected.

No new puzzle-solving tests were launched during this audit. No PR was merged.
