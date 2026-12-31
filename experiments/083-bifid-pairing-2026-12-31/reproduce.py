#!/usr/bin/env python3
"""Reproduce the Bifid pair provenance and cutoff facts for experiment 083."""
from pathlib import Path
import re, json

SOURCE = Path("raw/web/live/salphaseion/response.bin")
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

page = SOURCE.read_text(errors="replace")
textareas = re.findall(r"<textarea[^>]*>(.*?)</textarea>", page, flags=re.I | re.S)
if not textareas:
    raise SystemExit("No textarea found in source response")

compact = re.sub(r"\s+", "", textareas[0]).upper()
lead = compact[:91]
tail = compact[195:765]
if len(lead) != 91 or len(tail) != 570:
    raise SystemExit(f"Unexpected lead/tail lengths: {len(lead)}, {len(tail)}")

key = "".join(dict.fromkeys(lead))
square = key + "".join(ch for ch in ALPHABET if ch not in key)
if len(square) != 25 or len(set(square)) != 25:
    raise SystemExit(f"Invalid Bifid square: {square}")

coords = [divmod(square.index(ch), 5) for ch in tail]
flat = [v for pair in coords for v in pair]
n = len(tail)
decoded = "".join(square[5 * flat[i][0] + flat[n + i][1]] for i in range(n)) if False else ""
# Match the construction explicitly: split the flattened row/column stream in half.
decoded = "".join(square[5 * flat[i] + flat[n + i]] for i in range(n))

pairs = []
for k in range(285):
    ra, ca = coords[k]
    rb, cb = coords[k + 285]
    even = square[5 * ra + rb]
    odd = square[5 * ca + cb]
    assert decoded[2 * k] == even
    assert decoded[2 * k + 1] == odd
    pairs.append({"pair": k, "source_a": tail[k], "source_b": tail[k + 285],
                  "decoded_even": even, "decoded_odd": odd})

keep = [i for i, ch in enumerate(decoded[1::2]) if ch not in "IO"]
first10_odd = decoded[1::2][:10]
prefix49 = decoded[:98]
block91 = decoded[7:98]
span_a = tail[49:285]
span_b = tail[334:570]

assert first10_odd == "TSEDOMKAHS"
assert prefix49 == "BTCSEED" + block91
assert len(block91) == 91 and block91.endswith("Z")
assert len(span_a) == len(span_b) == 236
assert sum(i < 10 for i in keep) == 9

out = {
    "lead_length": len(lead),
    "tail_length": len(tail),
    "bifid_square": square,
    "decoded_prefix": decoded[:98],
    "first10_odd_rail": first10_odd,
    "block91": block91,
    "block91_ends_Z": block91.endswith("Z"),
    "retained_first10_pair_positions": sum(i < 10 for i in keep),
    "retained_total": len(keep),
    "after_sha_header_retained": sum(i >= 10 for i in keep),
    "after_z_retained": sum(i >= 49 for i in keep),
    "suffix_a_length": len(span_a),
    "suffix_b_length": len(span_b),
    "suffix_a": span_a,
    "suffix_b": span_b,
    "pairing_formula": "even=Square[row(TAIL[k]),row(TAIL[k+285])]; odd=Square[col(TAIL[k]),col(TAIL[k+285])]",
}
print(json.dumps(out, indent=2))
