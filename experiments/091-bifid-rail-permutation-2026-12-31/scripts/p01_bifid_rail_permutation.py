"""P01 — Bifid's coordinate rail-splitting permutation as a carrier.

This follows 081/CONTINUE Branch 8(b), after the selector stable-order
representations were closed in 090. It reads the exact full-period Bifid
coordinate rearrangement, not an arbitrary shuffle or fitted offset.

For N=570 ciphertext symbols, the 2N interleaved coordinates are
(r0,c0,r1,c1,...). Bifid separates them into (r0,...,r569,c0,...,c569).
The corresponding split-order permutation is [0,2,...,1138,1,3,...,1139].
Read that permutation, its inverse-rank, and its Lehmer code as uint16-BE
materials, forward/reverse, under only the established EVP/blob forms.
"""
from __future__ import annotations
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
OUT=EXP/"results"/"p01_bifid_rail_permutation_report.json"
ENGINE_PATH=ROOT/"experiments/081-order-as-carrier-2026-12-06/scripts/j04_permutation_key_material.py"

def load_engine():
    spec=importlib.util.spec_from_file_location("j04_engine",ENGINE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load certified J04 crypto/control engine")
    mod=importlib.util.module_from_spec(spec)
    sys.modules["j04_engine"]=mod
    spec.loader.exec_module(mod)
    return mod

def lehmer_code(order):
    unused=list(range(len(order)))
    out=[]
    for chosen in order:
        d=unused.index(chosen)
        out.append(d)
        unused.pop(d)
    return out

def decode_lehmer(code):
    unused=list(range(len(code)))
    out=[]
    for d in code:
        if not 0<=d<len(unused):
            raise ValueError("invalid Lehmer digit")
        out.append(unused.pop(d))
    return out

def u16be(values):
    return b"".join(int(x).to_bytes(2,"big") for x in values)

def build_materials(engine):
    page=engine.PRIMARY_PAGE.read_bytes()
    match=re.search(rb"<textarea[^>]*>(.*?)</textarea>",page,re.S)
    if not match:
        raise ValueError("primary SalPhaseIon textarea missing")
    compact=b"".join(match.group(1).split()).decode("ascii")
    if len(compact)!=1075:
        raise ValueError(f"compact stream length {len(compact)} != 1075")
    lead=compact[:91].upper()
    tail=compact[195:765].upper()
    square=engine.square("".join(dict.fromkeys(lead)))
    if len(tail)!=570:
        raise ValueError("TAIL570 length mismatch")
    # Reproduce the exact Bifid coordinate input and assert round-trip output.
    coords=[v for ch in tail for v in divmod(square.index(ch),5)]
    decoded=engine.decode(tail,square)
    if len(coords)!=1140 or len(decoded)!=570 or not decoded.startswith("BTCSEED"):
        raise ValueError("Bifid coordinate construction failed")
    n=len(tail)
    split_order=[2*i for i in range(n)]+[2*i+1 for i in range(n)]
    inverse=[0]*(2*n)
    for split_pos,source_pos in enumerate(split_order):
        inverse[source_pos]=split_pos
    lehmer=lehmer_code(split_order)
    if sorted(split_order)!=list(range(2*n)):
        raise AssertionError("split-order permutation is not bijective")
    if decode_lehmer(lehmer)!=split_order:
        raise AssertionError("Lehmer inverse failed")
    if any(inverse[split_order[k]]!=k for k in range(2*n)):
        raise AssertionError("inverse-rank failed")
    representations={
        "permutation":u16be(split_order),
        "inverse_rank":u16be(inverse),
        "lehmer":u16be(lehmer),
    }
    materials=[]
    for kind,data in representations.items():
        for direction,raw in (("forward",data),("reverse",data[::-1])):
            materials.append({
                "material_id":f"{kind}/bifid1140/{direction}",
                "byte_object":kind,"object":"bifid1140","direction":direction,
                "length":len(raw),"material_sha256":engine.sha256_hex(raw),
                "_bytes":raw,
            })
    construction={
        "tail_length":len(tail),"coordinate_count":len(coords),
        "decoded_length":len(decoded),"decoded_starts_BTCSEED":decoded.startswith("BTCSEED"),
        "permutation_entries":len(split_order),"serialization":"uint16 big-endian",
        "permutation_sha256":engine.sha256_hex(u16be(split_order)),
        "inverse_rank_sha256":engine.sha256_hex(u16be(inverse)),
        "lehmer_sha256":engine.sha256_hex(u16be(lehmer)),
        "permutation_bijective":True,"lehmer_roundtrip":True,"inverse_rank":True,
    }
    return materials,construction

def main():
    e=load_engine()
    canonical=e.build_objects()
    materials,construction=build_materials(e)
    blobs=e.build_blobs()
    # J04's planted round-trip control expects a stable material identifier.
    control_material=dict(materials[0])
    control_material["material_id"]="permutation/full256/forward"
    controls=e.run_controls(canonical,blobs,[control_material])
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
        "experiment":"091-bifid-rail-permutation-2026-12-31",
        "agent":"P01",
        "question":"Does the exact Bifid coordinate rail-splitting permutation carry decryption/plaintext material?",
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
        "interpretation_limit":"A negative closes only these exact uint16-BE rail-permutation representations under the six pinned blobs and established EVP forms. It does not close key-square geometry or the creator's full ordered pipeline."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 bifid-rail-permutation: attempts={len(records)} padding_valid={padding_valid} gate_passes={len(gate_passes)} controls={controls['all_pass']}")
    return 0 if controls["all_pass"] else 1

if __name__=="__main__":
    raise SystemExit(main())
