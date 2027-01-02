#!/usr/bin/env python3
"""Build the preregistered M-answer x Architect lw_core candidate family."""
from pathlib import Path
import hashlib
import json

SOURCE_COMMIT = "c48349a0ccb4fcb363dc79221925e17b9a7a8d08"
SOURCE_FILE = Path("vendor/combined-puzzle/gsmg-puzzle-kit/architect_letters_1539.txt")
EXPECTED_SOURCE_FILE_SHA = "06eb4337292a5d3ea9d06029fc55d9c74be8eaa1"
EXPECTED_ARCHITECT_SHA256 = "90829b510c3697569da47d2817f545f1e2a1cddd78e45f821dafcdab3dc0c281"
M = ["twentythreesixteenseven", "231607", "neo", "yourlife", "trace",
     "infrared", "theone", "anomaly", "101", "onehundredone"]
OFFSETS = [341, 371, 472, 479, 1238, 1483, 1539]

raw = SOURCE_FILE.read_bytes()
git_blob_payload = b"blob " + str(len(raw)).encode("ascii") + b"\x00" + raw
if hashlib.sha1(git_blob_payload).hexdigest() != EXPECTED_SOURCE_FILE_SHA:
    raise SystemExit("FAIL: pinned Architect Git blob SHA-1 mismatch")
architect = raw.decode("ascii").strip().lower()
if len(architect) != 1539 or hashlib.sha256(architect.encode("ascii")).hexdigest() != EXPECTED_ARCHITECT_SHA256:
    raise SystemExit("FAIL: Architect normalized length/SHA-256 mismatch")
windows = {architect[o-k:o] for o in OFFSETS for k in range(3, 28)}
if len(windows) != 175:
    raise SystemExit(f"FAIL: expected 175 unique windows, got {len(windows)}")
candidates = sorted({m+w for m in M for w in windows} | {w+m for m in M for w in windows})
if len(candidates) != 3500:
    raise SystemExit(f"FAIL: expected 3500 candidates, got {len(candidates)}")
out = Path("experiments/153-riddle-lwcore-canonical-runtime-2027-01-02/candidates.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("# Generated deterministically; M+L and L+M; no suffixes.\n" + "\n".join(candidates) + "\n", encoding="ascii")
print(json.dumps({
    "experiment": 153, "source_commit": SOURCE_COMMIT,
    "source_file_sha1": EXPECTED_SOURCE_FILE_SHA,
    "architect_sha256": EXPECTED_ARCHITECT_SHA256,
    "architect_chars": len(architect), "lw_core_windows": len(windows),
    "matrix_answers": M, "candidate_count": len(candidates),
    "orders": ["M+L", "L+M"], "candidate_file": str(out)
}, indent=2))
