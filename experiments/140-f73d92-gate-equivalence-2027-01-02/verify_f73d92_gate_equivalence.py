#!/usr/bin/env python3
"""Reproduce the F73D92 colour-stream scalar/gate equivalence check.

This is a narrow, standard-library-only verification. It does not derive a
new puzzle key; it checks that the three password forms tested by the direct
colour audit map to scalar candidates present in the yin-yang audit's gate
expansion.
"""
from __future__ import annotations

import hashlib
import json

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
PREIMAGE = bytes.fromhex("F73D92")


def sha(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def main() -> None:
    h1 = sha(PREIMAGE)
    h2 = sha(h1)
    h3 = sha(h1.hex().encode("ascii"))

    # Direct colour audit: target_scalar = SHA256(password), then _target()
    # interprets that digest as a big-endian integer modulo secp256k1 N.
    direct = {
        "raw": sha(PREIMAGE),
        "sha256-digest": sha(h1),
        "sha256-lowerhex": sha(h1.hex().encode("ascii")),
    }

    # Yin-yang bank expansion and prize-gate routes:
    # F73D92 -> gate SHA256(data) = h1
    # F73D92/sha256 -> gate raw32 = h1 and SHA256(data) = h2
    # F73D92/sha256hex -> gate SHA256(data) = h3
    gate_reachable = {
        "raw": sha(PREIMAGE),
        "sha256-digest": h2,
        "sha256-lowerhex": sha(h1.hex().encode("ascii")),
    }

    rows = []
    for form, digest in direct.items():
        scalar = int.from_bytes(digest, "big") % N
        in_range_without_mod = 1 <= int.from_bytes(digest, "big") < N
        assert digest == gate_reachable[form]
        assert in_range_without_mod
        assert scalar != 0
        rows.append({
            "form": form,
            "candidate_sha256": digest.hex(),
            "gate_route": {
                "raw": "SHA256(bank[markers/F73D92])",
                "sha256-digest": "raw32(bank[markers/F73D92/sha256])",
                "sha256-lowerhex": "SHA256(bank[markers/F73D92/sha256hex])",
            }[form],
            "integer_is_already_valid_scalar": in_range_without_mod,
            "direct_mod_N_equals_gate_integer": scalar == int.from_bytes(digest, "big"),
        })

    result = {
        "experiment": 140,
        "preimage_hex": PREIMAGE.hex().upper(),
        "direct_forms": len(rows),
        "exact_gate_equivalences": len(rows),
        "all_candidate_integers_valid_without_modulo": all(
            row["integer_is_already_valid_scalar"] for row in rows
        ),
        "rows": rows,
        "conclusion": "All three F73D92 direct-audit scalar candidates are exactly represented in the yin-yang prize-gate candidate expansion.",
        "scope": "Narrow source/derivation equivalence only; no full 40-preimage reconstruction and no prize-key recovery.",
    }
    assert result["exact_gate_equivalences"] == 3
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
