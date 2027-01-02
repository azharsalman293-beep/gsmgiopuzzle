"""P01 — LEAD91-derived Bifid square row/column geometry as carrier.

This follows 081/CONTINUE Branch 8(c) after 090 selector-order and 091
rail-splitting permutation families were CI-verified negative.

For each of the five rows and five columns of the exact LEAD91-keyed 5x5
Bifid square, derive the local permutation of its five cells by alphabetical
rank. Read only the concatenated row-local and column-local permutations,
their local inverse-ranks, and their local Lehmer codes. Values are 0..4,
serialized as bytes; test forward/reverse with established EVP forms.
"""
from __future__ import annotations
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
OUT=EXP/"results"/"p01_bifid_square_geometry_report.json"
ENGINE_PATH=ROOT/"experiments/081-order-as-carrier-2026-12-06/scripts/j04_permutation_key_material.py"
BIFID_ALPHABET="ABCDEFGHIKLMNOPQRSTUVWXYZ"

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

def local_geometry(lines):
    permutations=[]
    inverses=[]
    lehmer=[]
    for line in lines:
        if len(line)!=5 or len(set(line))!=5:
            raise ValueError("each square line must contain five distinct letters")
        order=sorted(range(5),key=lambda i:(BIFID_ALPHABET.index(line[i]),i))
        inv=[0]*5
        for rank,pos in enumerate(order):
            inv[pos]=rank
        code=lehmer_code(order)
        if decode_lehmer(code)!=order:
            raise AssertionError("local Lehmer inverse failed")
        if any(inv[order[k]]!=k for k in range(5)):
            raise AssertionError("local inverse-rank failed")
        permutations.extend(order)
        inverses.extend(inv)
        lehmer.extend(code)
    return bytes(permutations),bytes(inverses),bytes(lehmer)

def build_materials(engine):
    page=engine.PRIMARY_PAGE.read_bytes()
    m=re.search(rb"<textarea[^>]*>(.*?)</textarea>",page,re.S)
    if not m:
        raise ValueError("primary SalPhaseIon textarea missing")
    compact=b"".join(m.group(1).split()).decode("ascii")
    if len(compact)!=1075:
        raise ValueError("compact stream length mismatch")
    lead=compact[:91].upper()
    key="".join(dict.fromkeys(lead))
    square=engine.square(key)
    if len(square)!=25 or set(square)!=set(BIFID_ALPHABET):
        raise ValueError("LEAD91 Bifid square is not a 25-letter permutation")
    rows=[square[5*r:5*r+5] for r in range(5)]
    cols=["".join(square[5*r+c] for r in range(5)) for c in range(5)]
    materials=[]
    hashes={}
    for axis,lines in (("rows",rows),("columns",cols)):
        forms=local_geometry(lines)
        for kind,data in zip(("permutation","inverse_rank","lehmer"),forms):
            hashes[f"{axis}_{kind}"]=engine.sha256_hex(data)
            for direction,raw in (("forward",data),("reverse",data[::-1])):
                materials.append({
                    "material_id":f"{axis}_{kind}/square25/{direction}",
                    "axis":axis,"representation":kind,"direction":direction,
                    "length":len(raw),"material_sha256":engine.sha256_hex(raw),
                    "_bytes":raw,
                })
    construction={
        "lead_length":len(lead),"lead_sha256":engine.sha256_hex(lead.encode("ascii")),
        "key_length":len(key),"square_length":len(square),
        "square_sha256":engine.sha256_hex(square.encode("ascii")),
        "row_strings_sha256":engine.sha256_hex("".join(rows).encode("ascii")),
        "column_strings_sha256":engine.sha256_hex("".join(cols).encode("ascii")),
        "all_five_row_permutations_valid":True,
        "all_five_column_permutations_valid":True,
        "all_local_lehmer_roundtrips":True,
        "all_local_inverse_ranks":True,
        "geometry_hashes":hashes,
    }
    return materials,construction

def main():
    e=load_engine()
    canonical=e.build_objects()
    materials,construction=build_materials(e)
    blobs=e.build_blobs()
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
    expected=12*3*6*2
    if len(records)!=expected:
        raise AssertionError(f"attempt count {len(records)} != {expected}")
    report={
        "experiment":"092-bifid-square-geometry-2026-12-31",
        "agent":"P01",
        "question":"Does the LEAD91-derived Bifid square's local row/column geometry carry decryption/plaintext material?",
        "construction":construction,
        "materials":[{k:v for k,v in m.items() if not k.startswith("_")} for m in materials],
        "blobs":[{k:v for k,v in b.items() if not k.startswith("_")} for b in blobs],
        "declared_counts":{"axes":2,"representations_per_axis":3,"directions":2,
                           "materials":12,"forms_per_material":3,"blobs":6,
                           "digests":2,"attempts":432},
        "executed_counts":{"axes":2,"representations_per_axis":3,"directions":2,
                           "materials":len(materials),"forms_per_material":len(e.FORMS),
                           "blobs":len(blobs),"digests":len(e.DIGESTS),
                           "attempts":len(records),"padding_valid":padding_valid,
                           "plaintext_gate_passes":len(gate_passes)},
        "controls":controls,
        "plaintext_gate_passes":gate_passes,
        "attempts":records,
        "hits":[],
        "interpretation_limit":"A negative closes only these exact local row/column permutation, inverse-rank and Lehmer representations under established EVP/blob forms. It does not prove the creator's full ordered pipeline has been exhausted."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 bifid-square-geometry: attempts={len(records)} padding_valid={padding_valid} gate_passes={len(gate_passes)} controls={controls['all_pass']}")
    return 0 if controls["all_pass"] else 1

if __name__=="__main__":
    raise SystemExit(main())
