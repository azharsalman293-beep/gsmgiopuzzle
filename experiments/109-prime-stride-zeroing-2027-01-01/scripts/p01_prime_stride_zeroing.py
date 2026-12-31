from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXP = Path(__file__).resolve().parents[1]
PRIMARY = ROOT / "raw/web/live/salphaseion/response.bin"
OUT = EXP / "results" / "p01_prime_stride_zeroing_report.json"
EXPECTED_SHA = "a83d3de7810f26b19b4965339b76d403e44f6b6877e5d7de2555480ca1779d77"
PRIMES = (2, 3, 5, 7)
ALPHABET = set("ABCDEFGHI")


def value(ch: str) -> int:
    if ch == "0":
        return 0
    if ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        return ord(ch) - 64
    raise ValueError(f"unexpected output character: {ch!r}")


def half_sums(text: str):
    if len(text) < 2 or len(text) % 2:
        return None
    mid = len(text) // 2
    return sum(map(value, text[:mid])), sum(map(value, text[mid:]))


def build_source():
    raw = PRIMARY.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA, (digest, EXPECTED_SHA)
    matches = re.findall(rb"<textarea[^>]*>(.*?)</textarea>", raw, re.S)
    assert len(matches) >= 1
    compact = b"".join(matches[0].split()).decode("ascii").upper()
    assert len(compact) >= 765
    tail = compact[195:765]
    assert len(tail) == 570
    assert set(tail) <= ALPHABET, sorted(set(tail) - ALPHABET)
    return digest, tail[:285], tail[285:]


def transform(a: str, b: str, p: int, mask: str, semantics: str):
    out = []
    selected = []
    for i, (ca, cb) in enumerate(zip(a, b)):
        hit = (i + 1) % p == 0
        if hit:
            selected.append(i)
        for rail, ch in (("A", ca), ("B", cb)):
            zero_this = hit and (mask == "both" or mask == rail)
            if not zero_this:
                out.append(ch)
            elif semantics == "zero":
                out.append("0")
    return "".join(out), selected


def main():
    digest, a, b = build_source()
    assert len(a) == len(b) == 285

    # Small, independent unit fixtures for the observable.
    assert half_sums("ABCCBA") == (6, 6)
    assert half_sums("ABCCBB") == (6, 7)
    assert half_sums("0ABC") == (1, 5)

    rows = []
    for p in PRIMES:
        expected = [i for i in range(285) if (i + 1) % p == 0]
        assert len(expected) == 285 // p
        for mask in ("A", "B", "both"):
            for semantics in ("delete", "zero"):
                output, selected = transform(a, b, p, mask, semantics)
                assert selected == expected
                changed = len(selected) * (2 if mask == "both" else 1)
                assert changed > 0
                # Independently reconstruct the expected serialized output.
                expected_chars = []
                for i, (ca, cb) in enumerate(zip(a, b)):
                    hit = (i + 1) % p == 0
                    for rail, ch in (("A", ca), ("B", cb)):
                        chosen = hit and (mask == "both" or mask == rail)
                        if chosen:
                            if semantics == "zero":
                                expected_chars.append("0")
                        else:
                            expected_chars.append(ch)
                assert output == "".join(expected_chars)
                sums = half_sums(output)
                eligible = sums is not None
                balanced = bool(eligible and changed and sums[0] == sums[1])
                rows.append({
                    "prime_stride": p,
                    "mask": mask,
                    "semantics": semantics,
                    "selected_pair_count": len(selected),
                    "changed_character_count": changed,
                    "output_length": len(output),
                    "eligible_even_length": eligible,
                    "half_sums": list(sums) if sums is not None else None,
                    "absolute_half_sum_difference": abs(sums[0] - sums[1]) if sums else None,
                    "yin_yang_balance_event": balanced,
                    "output_sha256": hashlib.sha256(output.encode("ascii")).hexdigest(),
                })

    assert len(rows) == 24
    result = {
        "experiment": "109-prime-stride-zeroing",
        "status": "EXECUTED",
        "puzzle_status": "NOT_SOLVED",
        "primary_sha256": digest,
        "source": {"tail_length": 570, "rail_A_length": len(a), "rail_B_length": len(b),
                   "pair_indexing": "one-based pair ordinal; selected iff ordinal mod p == 0"},
        "controls": {
            "source_hash_match": True,
            "alphabet_A_to_I": True,
            "pair_count": 285,
            "prime_strides": list(PRIMES),
            "expected_selected_counts": {str(p): 285 // p for p in PRIMES},
            "fixtures_pass": True,
            "unselected_order_preserved": True,
            "registered_cases": 24,
            "post_hoc_scans": False,
        },
        "summary": {
            "cases": len(rows),
            "eligible_even_length_cases": sum(r["eligible_even_length"] for r in rows),
            "balance_events": sum(r["yin_yang_balance_event"] for r in rows),
            "minimum_half_sum_difference": min(
                r["absolute_half_sum_difference"] for r in rows
                if r["absolute_half_sum_difference"] is not None
            ),
        },
        "results": rows,
        "interpretation_limit": "Prime-stride zeroing and half-sum balance only; no plaintext, intent, key, or prize claim."
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
