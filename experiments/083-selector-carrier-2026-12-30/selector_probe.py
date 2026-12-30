"""Bounded, offline Selector-carrier test; no key material is emitted."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/070-binary-partitions-2026-10-13"))
import probe
sys.path.insert(0, str(ROOT / "experiments/069-prime-balance-2026-10-13"))
import offline_oracle as O

LABELS = "BCDE"
TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe": "prize-main",
    "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa": "prize-halving",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9": "third-door",
}
CONTROL_TARGETS = {
    "1MsHWS1BnwMc3tLE8G35UXsS58fKipzB7a": "control-uncompressed",
    "1Q1pE5vPGEEMqRcVRMbtBK842Y6Pzo6nK9": "control-compressed",
}

def pack(bits):
    assert len(bits) == 512 and set(bits) <= {0, 1}
    return bytes(sum(bits[i+j] << (7-j) for j in range(8))
                 for i in range(0, len(bits), 8))

def unpack(raw):
    return [(b >> (7-j)) & 1 for b in raw for j in range(8)]

def make_bits(text, mapping, pair_order, complement):
    out = []
    for c in text:
        v = mapping[c]
        pair = [(v >> 1) & 1, v & 1] if pair_order == "msb-first" else [v & 1, (v >> 1) & 1]
        out.extend(x ^ complement for x in pair)
    return out

def main():
    data = probe.inputs()
    selector = data["selector"]
    assert len(selector) == 256 and set(selector) == set(LABELS)
    mappings = {
        "A1Z26-mod4": {c: (ord(c)-64) % 4 for c in LABELS},
        "ordinal-BCDE": {c: i for i,c in enumerate(LABELS)},
    }
    controls = {}
    planted = bytes.fromhex("11"*32)
    for style, address in O.addresses(planted).items():
        controls[style] = address
    control_hits = O.gate(planted, CONTROL_TARGETS)
    assert len(control_hits) == 2

    candidates = {}
    roundtrips = 0
    for direction, text in (("forward", selector), ("reverse", selector[::-1])):
        for map_name, mapping in mappings.items():
            for pair_order in ("msb-first", "lsb-first"):
                for complement in (0, 1):
                    bits = make_bits(text, mapping, pair_order, complement)
                    raw = pack(bits)
                    assert unpack(raw) == bits
                    roundtrips += 1
                    label = f"{direction}/{map_name}/{pair_order}/xor{complement}"
                    materials = {
                        label+"/first32": raw[:32],
                        label+"/last32": raw[32:],
                        label+"/sha256-64": hashlib.sha256(raw).digest(),
                        label+"/sha256-first32": hashlib.sha256(raw[:32]).digest(),
                        label+"/sha256-last32": hashlib.sha256(raw[32:]).digest(),
                        label+"/sha256-reverse64": hashlib.sha256(raw[::-1]).digest(),
                    }
                    for name, key in materials.items():
                        candidates.setdefault(key, []).append(name)

    records, hits, valid = [], [], 0
    for key, labels in candidates.items():
        is_valid = 0 < int.from_bytes(key, "big") < O.N
        valid += int(is_valid)
        found = O.gate(key, TARGETS) if is_valid else []
        records.append({
            "labels": labels,
            "sha256_of_candidate": hashlib.sha256(key).hexdigest(),
            "valid_scalar": is_valid,
            "hits": [{"kind": h["kind"], "address": h["address"],
                      "serialization": h["serialization"]} for h in found],
        })
        hits.extend(records[-1]["hits"])
    report = {
        "experiment": "selector-carrier-2026-12-30",
        "primary_source_sha256": hashlib.sha256(data["page"]).hexdigest(),
        "selector_sha256": hashlib.sha256(selector.encode()).hexdigest(),
        "selector_length": len(selector),
        "selector_counts": {c: selector.count(c) for c in LABELS},
        "pre_registered_maps": mappings,
        "pre_registered_forms": [
            "A1Z26 modulo 4 and ordinal B,C,D,E",
            "forward and reverse symbol order",
            "MSB-first and LSB-first two-bit packing",
            "no complement and XOR-1 complement",
            "first/last 32-byte halves; SHA256 of full, halves and reversed full",
        ],
        "controls": {
            "planted_private_key_11_reproduces_both_independent_addresses": len(control_hits)==2,
            "planted_addresses": controls,
            "all_pack_unpack_roundtrips": roundtrips == 16,
            "roundtrips": roundtrips,
        },
        "candidate_unique_materials": len(records),
        "valid_32_byte_scalars": valid,
        "hits": hits,
        "records": records,
        "interpretation_limit": "A zero-hit result closes only these fixed two mappings and serialization forms; it does not disprove other primary-supported Selector readings."
    }
    (HERE/"selector_report.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({k:report[k] for k in ("selector_length","selector_counts","controls","candidate_unique_materials","valid_32_byte_scalars","hits")}, indent=2))
    assert all(report["controls"].values())

if __name__ == "__main__":
    main()
