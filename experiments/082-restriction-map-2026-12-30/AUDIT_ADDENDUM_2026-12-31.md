# Experiment 082 — audit correction (2026-12-31)

K01 did execute. The result is present in CI artifacts from runs 52924614663 and 52924770468, including artifact 18312463854.

The reported D=0 results are **not independent evidence**: child sets are restrictions of the parent set and both are stably sorted using the same (value, original-index) key. Restricting a sorted sequence preserves relative order by definition. The Monte Carlo p=0.0 in the JSON is not an appropriate significance claim for this construction-determined statistic.

Correct interpretation: the script confirms its implementation and fixtures; it does not establish a hidden order carrier or solve the puzzle.
