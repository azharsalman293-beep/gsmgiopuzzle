# Continue after Experiment 101

1. Any candidate plaintext must pass the C04 structured gate; any 32-byte output must also pass the exact target-address oracle.
2. If no hits, close only the tested last-seven-word indexing and first/last-letter serializations.
3. Next step must derive a new operation from the primary hint chain; do not expand word lists or try arbitrary letter permutations.


The primary structural reading is 7 row sums → 7 content words and 5 column sums → 5-word suffix using modulo-5; keep the zero-based row interpretation as a control only.
