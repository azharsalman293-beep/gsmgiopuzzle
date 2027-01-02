# Experiment 143 — historical attempt crosswalk (first executable pass)

Date: 2027-01-02  
Status: **EXECUTED / PRELIMINARY INVENTORY — NOT A COMPLETE CROSSWALK**  
Puzzle status: **NOT SOLVED**

## Why this was run

The 2026-12-31 audit explicitly requires a crosswalk between historical attempts v1-v78 and modern experiment directories 003-108 before proposing another overlapping cryptanalytic test. The purpose is to distinguish an actually executed negative from a source-only note, missing script, or missing artifact.

## Execution

- Branch: codex/experiment-110-screen-line-stop-20270101
- Commit containing the builder/workflow: 35593034fda3a975b4996cecfa36892c7fb41d93
- GitHub Actions run: https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53274472373
- Job: build-crosswalk — **success**
- Python: 3.11.18
- Artifact: https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53274472373/artifacts/18455099303
- Artifact SHA-256: 73edda10dce5a573d1b816d99e717c563eebe9d2a22b479bd9037033836c81a9

## First-pass counts

The executable builder read the 871-line historical ATTEMPT_LOG and inventoried the current branch:

| Measure | Result |
|---|---:|
| Historical ID slots | 78 (v1-v78) |
| Modern experiment directories present | 63 |
| Distinct file references parsed | 253 |
| Exact-path or basename matches | 7 |
| Unresolved references in this branch snapshot | 246 |

These are **file-reference coverage counts**, not counts of missing experiments. The builder intentionally does not infer semantic equivalence from titles or similar wording. An unresolved reference means that the referenced file was not found by exact path or basename in this branch snapshot; it may exist in upstream history, another branch, an artifact, or under a changed name.

## Relevant findings

1. The 142 runtime dual-prize gate completed successfully in run 53274079025. It reproduced 40 unique colour preimages and 120 scalar derivations, checked 120 unique nonzero scalar candidates, passed the canonical target self-check and synthetic dual-target positive control, and found zero matches against the two funded addresses.
2. The canonical target source distinguishes the funded addresses from the solver-derived Cosmic base-38 halves. The actual funded addresses are 1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe and 17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa. The historical secondary Cosmic-derived addresses are different; the shared labels “Half/Better Half” must not be used without stating which objects are meant.
3. The current branch has experiment 138, 140, 141 and 142 directories, but no experiment 139 directory was found. Experiment 140 refers to work from 138-139, so the missing 139 record needs a history/branch/artifact check before the 138-141 coverage story is treated as complete.
4. Experiment 110 is a derivation stop, not a negative cipher result: it selected no unique screen line or key rule and ran no cipher.
5. The historical log already records extensive second-door/rabbit, off-white-cell, prime-zeroing, rotational-inversion and post-479 tests. No such family was rerun in this pass.

## CI note

The separate repository-wide CI workflow is not the same as the Experiment 143 job. In run 53274079071, repository tests passed, but phase-1 returned exit code 1. The log identifies known control failures: G09 in experiment 079 had P2=False; H03 in experiment 080 had A1=False; H09 in experiment 080 reported only 8/10 asserted pairs. Phase 2 then ran: G10 and H10 were marked INCOMPLETE, while the other listed census jobs completed. These are existing 079/080 control limitations, not failures of the Experiment 142 or 143 jobs. The newer CI run after adding the independent crosswalk job is being checked separately.

## Limitations and next audit actions

- This first pass does not yet map every v-ID to a specific modern experiment 003-108.
- Seven matching file references are not proof that the corresponding historical tests ran; execution evidence still needs to be linked.
- The next pass must reconcile each v-ID with its source preregistration, script, audit JSON, report, CI run and artifact, and then map only demonstrably equivalent modern experiments.
- Check the missing experiment 139 against branch history and workflow artifacts.
- Keep the two funded addresses as the final acceptance gate; do not accept any secondary wallet, intermediate plaintext, padding hit, or plausible scalar format.

No new private-key candidates were generated in Experiment 143. No solution was found or claimed.
