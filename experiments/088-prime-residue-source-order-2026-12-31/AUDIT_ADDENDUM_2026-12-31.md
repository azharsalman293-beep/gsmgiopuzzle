# Experiments 087–088 — audit correction (2026-12-31)

Both scripts executed successfully in CI run 52846017703, job 163591421118, artifact 18280601913. Their logs show `PROBE_EXIT rc=0` for both scripts and the uploaded JSON reports.

- 087 source-order provenance: controls pass and payload/selector reproduce 072. Nominal p-values for post-Bifid payload are small (about 0.0005 on full256 and 0.0007 on after_Z), but payload symbol and payload-square-cell index are deterministic one-to-one encodings of the same feature. They are not independent confirmations. Multiple registered measurements were not family-wise corrected, so these are exploratory nominal associations only.
- 088 prime-residue source-order: the fixed 24-comparison test across moduli 2,3,5,7 ran with 10,000 conditional trials and max-statistic family-wise correction. No corrected association was found; family-wise p-values are high (minimum about 0.738).

Neither result is a plaintext, key, or proof of creator intent. The original “CI PENDING” protocol labels are stale for the 087/088 scripts.
