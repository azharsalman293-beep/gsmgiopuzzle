"""P01 — read the selector rail's own stable-order permutation as data.

This is the next unclosed carrier named by 081/CONTINUE Branch 8.
It does NOT repeat the already-tested selector arithmetic, 2-bit encodings,
24 bucketed payload routes, or payload-rail sorting permutations.

Construction: canonical 256-position selector B/C/D/E from 076 D02.
Stable order = all original positions sorted by (selector class B<C<D<E,
original position). Read only its permutation, inverse-rank and Lehmer
representations, forward/reverse, as candidate material under the exact
EVP forms already used by 081/J04. Six pinned blobs and known controls
are reused unchanged. No new cipher, offset, mask, or index scan.
"""
from __future__ import annotations
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "results" / "p01_selector_order_carrier_report.json"
ENGINE_PATH = ROOT / "experiments/081-order-as-carrier-2026-12-06/scripts/j04_permutation_key_material.py"

def load_engine():
    spec = importlib.util.spec_from_file_location("j04_engine", ENGINE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load certified J04 crypto/control engine")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["j04_engine"] = mod
    spec.loader.exec_module(mod)
    return mod

def lehmer_code(order: list[int]) -> list[int]:
    unused = list(range(len(order)))
    out = []
    for chosen in order:
        digit = unused.index(chosen)
        out.append(digit)
        unused.pop(digit)
    return out

def decode_lehmer(code: list[int]) -> list[int]:
    unused = list(range(len(code)))
    out = []
    for digit in code:
        if not 0 <= digit < len(unused):
            raise ValueError("invalid Lehmer digit")
        out.append(unused.pop(digit))
    return out

def build_materials(engine, canonical):
    selector = canonical["selector"]
    if len(selector) != 256 or set(selector) != set("BCDE"):
        raise ValueError("selector rail must be exactly 256 B/C/D/E symbols")
    class_rank = {c:i for i,c in enumerate("BCDE")}
    order = sorted(range(256), key=lambda i:(class_rank[selector[i]], i))
    rank = [0]*256
    for k, original in enumerate(order):
        rank[original] = k
    lehmer = lehmer_code(order)
    if sorted(order) != list(range(256)):
        raise AssertionError("selector permutation is not bijective")
    if decode_lehmer(lehmer) != order:
        raise AssertionError("Lehmer inverse fixture failed")
    if any(rank[order[k]] != k for k in range(256)):
        raise AssertionError("rank/permutation inverse failed")
    representations = {
        "permutation": bytes(order),
        "lehmer": bytes(lehmer),
        "rank": bytes(rank),
    }
    materials=[]
    for kind,data in representations.items():
        for direction,raw in (("forward",data),("reverse",data[::-1])):
            materials.append({
                "material_id":f"{kind}/full256/{direction}",
                "byte_object":kind,"object":"full256","direction":direction,
                "length":len(raw),"material_sha256":engine.sha256_hex(raw),
                "_bytes":raw,
            })
    return materials, {
        "selector_counts":{c:selector.count(c) for c in "BCDE"},
        "selector_sha256":engine.sha256_hex(selector.encode("ascii")),
        "stable_order_sha256":engine.sha256_hex(bytes(order)),
        "rank_sha256":engine.sha256_hex(bytes(rank)),
        "lehmer_sha256":engine.sha256_hex(bytes(lehmer)),
        "permutation_bijective":True,
        "lehmer_roundtrip":True,
        "rank_inverse":True,
    }

def main():
    e=load_engine()
    canonical=e.build_objects()
    materials,construction=build_materials(e,canonical)
    blobs=e.build_blobs()
    controls=e.run_controls(canonical,blobs,materials)
    records=[]
    gate_passes=[]
    padding_valid=0
    for blob in blobs:
        for material in materials:
            for form in e.FORMS:
                password=e.password_for(material,form)
                for digest in e.DIGESTS:
                    raw=e.evp_decrypt(blob["_ct"],blob["_salt"],password,digest)
                    body=e.strict_unpad(raw)
                    gate=False
                    if body is not None:
                        padding_valid+=1
                        gate=bool(e.plaintext_gate(body)["gate_pass"])
                        if gate:
                            gate_passes.append({
                                "material_id":material["material_id"],
                                "material_sha256":material["material_sha256"],
                                "form":form,"blob_id":blob["blob_id"],
                                "digest":digest,"plaintext_length":len(body),
                                "plaintext_sha256":e.sha256_hex(body),
                            })
                    records.append({
                        "material_id":material["material_id"],
                        "material_sha256":material["material_sha256"],
                        "form":form,"blob_id":blob["blob_id"],
                        "digest":digest,"padding_valid":body is not None,
                        "gate_pass":gate,
                    })
    expected=6*3*6*2
    if len(records)!=expected:
        raise AssertionError(f"attempt count {len(records)} != {expected}")
    report={
        "experiment":"090-selector-order-carrier-2026-12-31",
        "agent":"P01",
        "question":"Does the selector rail's own stable sorting permutation carry readable/decryption material?",
        "construction":construction,
        "materials":[{k:v for k,v in m.items() if not k.startswith("_")} for m in materials],
        "blobs":[{k:v for k,v in b.items() if not k.startswith("_")} for b in blobs],
        "declared_counts":{"materials":6,"forms_per_material":3,"blobs":6,"digests":2,"attempts":216},
        "executed_counts":{"materials":len(materials),"forms_per_material":len(e.FORMS),
                           "blobs":len(blobs),"digests":len(e.DIGESTS),"attempts":len(records),
                           "padding_valid":padding_valid,"plaintext_gate_passes":len(gate_passes)},
        "controls":controls,
        "plaintext_gate_passes":gate_passes,
        "attempts":records,
        "hits":[],
        "interpretation_limit":"A negative closes only these six selector-permutation representations under the six pinned blobs and two established EVP digests. It does not close the rail-interleaving permutation or key-square geometry."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 selector-order-carrier: attempts={len(records)} padding_valid={padding_valid} gate_passes={len(gate_passes)} controls={controls['all_pass']}")
    return 0 if controls["all_pass"] else 1

if __name__=="__main__":
    raise SystemExit(main())
