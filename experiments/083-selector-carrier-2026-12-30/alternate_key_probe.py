"""Verify the only alternate 9-letter Bifid key surviving both header and 256-keep gates."""
from __future__ import annotations
import hashlib, hmac, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/069-prime-balance-2026-10-13"))
import offline_oracle as O

ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe": "prize-main",
    "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa": "prize-halving",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9": "third-door",
}
CONTROL_TARGETS = {
    "1MsHWS1BnwMc3tLE8G35UXsS58fKipzB7a": "control-uncompressed",
    "1Q1pE5vPGEEMqRcVRMbtBK842Y6Pzo6nK9": "control-compressed",
}

def square(key):
    return key + "".join(c for c in ALPHABET if c not in key)

def decode(text, sq):
    coords = [v for c in text for v in divmod(sq.index(c), 5)]
    n = len(text)
    return "".join(sq[5*r+c] for r,c in zip(coords[:n], coords[n:]))

def encode(text, sq):
    rows, cols = zip(*(divmod(sq.index(c), 5) for c in text))
    coordinates = rows + cols
    return "".join(sq[5*coordinates[i]+coordinates[i+1]] for i in range(0,len(coordinates),2))

def pack(bits):
    assert len(bits) % 8 == 0 and set(bits) <= {0,1}
    return bytes(sum(bits[i+j] << (7-j) for j in range(8))
                 for i in range(0,len(bits),8))

def build(page):
    ta = re.findall(rb"<textarea[^>]*>(.*?)</textarea>", page, re.S)[0]
    compact = b"".join(ta.split()).decode("ascii").upper()
    lead, tail = compact[:91], compact[195:765]
    first_seen = "".join(dict.fromkeys(lead))
    return ta, lead, tail, first_seen

def main():
    page = (ROOT/"raw/web/live/salphaseion/response.bin").read_bytes()
    ta, lead, tail, first_seen = build(page)
    audit = json.loads((ROOT/"experiments/069-prime-balance-2026-10-13/bifid_audit.json").read_text())
    listed = [x["key"] for x in audit["key_order_census"]["header_matches"]
              if x["after_IO_deletion"] == 256]
    assert listed == ["DBIFHCEGA", "ECGAHBDIF"]
    assert first_seen == "DBIFHCEGA" and len(tail) == 570

    planted = bytes.fromhex("11"*32)
    assert len(O.gate(planted, CONTROL_TARGETS)) == 2

    records = []
    for key in listed:
        sq = square(key)
        decoded = decode(tail, sq)
        assert decoded.startswith("BTCSEED") and encode(decoded, sq) == tail
        keep = [i for i,c in enumerate(decoded[1::2]) if c not in "IO"]
        payload = "".join(decoded[2*i+1] for i in keep)
        selector = "".join(decoded[2*i] for i in keep)
        assert len(keep) == len(payload) == len(selector) == 256
        rows_a = [sq.index(tail[i])//5 for i in keep]
        rows_b = [sq.index(tail[285+i])//5 for i in keep]
        pair_bits = [bit for a,b in zip(rows_a,rows_b) for bit in (a,b)]
        a32, b32 = pack(rows_a), pack(rows_b)
        pair64 = pack(pair_bits)
        seeds = {
            "coordinate-A": a32, "coordinate-B": b32,
            "interleaved-first-half": pair64[:32],
            "interleaved-last-half": pair64[32:],
            "coordinate-xor": bytes(a^b for a,b in zip(a32,b32)),
            "interleaved-full": pair64,
            "coordinate-A-then-B": a32+b32,
            "coordinate-B-then-A": b32+a32,
        }
        seeds.update({name+"/complement":bytes(x^255 for x in value)
                      for name,value in list(seeds.items())})
        materials = dict(seeds)
        materials.update({name+"/BIP32-master":hmac.new(b"Bitcoin seed", value, hashlib.sha512).digest()[:32]
                          for name,value in seeds.items()})
        evaluations = []
        for name, material in materials.items():
            result = O.evaluate(material, O.primary_blobs(), TARGETS)
            evaluations.append({
                "label": name,
                "material_sha256": hashlib.sha256(material).hexdigest(),
                "direct_hits": result["direct_hits"],
                "lock_hits": result["lock_hits"],
            })
        text_evaluations = {}
        for label, material in {
            "payload":payload.encode(), "selector":selector.encode(),
            "block91":decoded[7:98].encode(), "decoded570":decoded.encode(),
        }.items():
            result = O.evaluate(material, O.primary_blobs(), TARGETS)
            text_evaluations[label] = {
                "sha256":hashlib.sha256(material).hexdigest(),
                "direct_hits":result["direct_hits"],
                "lock_hits":result["lock_hits"],
            }
        records.append({
            "key_order":key,
            "is_first_occurrence_key":key==first_seen,
            "square_rows":[sq[i:i+5] for i in range(0,25,5)],
            "decoded_header":decoded[:7],
            "decoded_sha256":hashlib.sha256(decoded.encode()).hexdigest(),
            "payload_sha256":hashlib.sha256(payload.encode()).hexdigest(),
            "selector_sha256":hashlib.sha256(selector.encode()).hexdigest(),
            "block91_sha256":hashlib.sha256(decoded[7:98].encode()).hexdigest(),
            "selector_counts":{c:selector.count(c) for c in "BCDE"},
            "coordinate_material_count":len(evaluations),
            "coordinate_materials":evaluations,
            "text_materials":text_evaluations,
            "hits":[h for x in evaluations for h in x["direct_hits"]+x["lock_hits"]],
        })
    report={
        "experiment":"alternate-bifid-key-2026-12-30",
        "primary_sha256":hashlib.sha256(page).hexdigest(),
        "source_tail_sha256":hashlib.sha256(tail.encode()).hexdigest(),
        "exhaustive_9_factorial_census":362880,
        "header_matches":8,
        "keys_passing_both_header_and_256_keep":listed,
        "controls":{"known_private_key_reproduces_two_control_addresses":True,
                    "decode_encode_roundtrip":True},
        "records":records,
        "hits":[h for x in records for h in x["hits"]],
        "interpretation_limit":"The alternative key is a finite survivor of the stated header/keep filters, not a primary-established key. Zero hits closes only the listed coordinate and text material forms."
    }
    (HERE/"alternate_key_report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({
        "keys":listed,
        "records":[{"key_order":x["key_order"],"payload_sha256":x["payload_sha256"],
                    "selector_counts":x["selector_counts"],
                    "coordinate_material_count":x["coordinate_material_count"],
                    "hits":len(x["hits"]),
                    "text_hits":sum(len(v["direct_hits"])+len(v["lock_hits"]) for v in x["text_materials"].values())}
                   for x in records],
        "total_hits":len(report["hits"])
    },indent=2))
    assert all(report["controls"].values())

if __name__=="__main__":
    main()
