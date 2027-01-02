# Continue — after Experiment 082

Wait for CI and inspect K01's result JSON before choosing the next probe.

1. If full256 -> after_SHA_header is YES and after_SHA_header -> after_Z is YES, both cuts preserve within-class order. Do not repeat the same restriction test; investigate primary construction evidence for why those source_pair cutoffs arise.
2. If full256 -> after_SHA_header is NO but full256 -> after_Z remains YES, the after_Z relation is specific to the later cut or a special property of the surviving positions. Inspect per-class discordance pairs before designing a targeted test.
3. If full256 -> after_SHA_header is YES but after_SHA_header -> after_Z is NO, the first cut preserves order but the second does not; inspect the per-class order differences and verify the source_pair construction.
4. If controls fail, all relation readings are inconclusive; repair the failed control before interpretation.

No branch is a puzzle solution by itself. A prize claim requires independently verified derivation through oracle_verified.py and a complete primary-grounded construction chain.
