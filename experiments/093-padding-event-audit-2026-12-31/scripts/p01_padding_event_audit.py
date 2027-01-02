"""P01 — audit only the two padding-valid outputs from experiment 092.

No new search. Reconstruct the exact LEAD91 square geometry and re-run
only the two already-observed attempts, then record non-sensitive
plaintext-gate diagnostics (length/hash/ratios/markers only). Never
write decrypted bytes or candidate key material to the report.
"""
from __future__ import annotations
import importlib.util
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
OUT=EXP/"results"/"p01_padding_event_audit_report.json"
ENGINE_PATH=ROOT/"experiments/081-order-as-carrier-2026-12-06/scripts/j04_permutation_key_material.py"
SOURCE_092=ROOT/"experiments/092-bifid-square-geometry-2026-12-31/scripts/p01_bifid_square_geometry.py"

def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod

def main():
    e=load_module("j04_engine",ENGINE_PATH)
    p=load_module("exp092_geometry",SOURCE_092)
    canonical=e.build_objects()
    materials,construction=p.build_materials(e)
    blobs=e.build_blobs()
    by_material={m["material_id"]:m for m in materials}
    by_blob={b["blob_id"]:b for b in blobs}
    targets=[
      {"material":"rows_lehmer/square25/forward","form":"sha256_hex_ascii","blob":"phase3.2","digest":"md5"},
      {"material":"rows_lehmer/square25/forward","form":"raw_bytes","blob":"cosmic","digest":"md5"},
    ]
    control_material=dict(materials[0])
    control_material["material_id"]="permutation/full256/forward"
    controls=e.run_controls(canonical,blobs,[control_material])
    results=[]
    for item in targets:
        material=by_material[item["material"]]
        blob=by_blob[item["blob"]]
        password=e.password_for(material,item["form"])
        raw=e.evp_decrypt(blob["_ct"],blob["_salt"],password,item["digest"])
        body=e.strict_unpad(raw)
        if body is None:
            raise AssertionError(f"registered padding event no longer reproduces: {item}")
        metrics=e.plaintext_gate(body)
        results.append({
            **item,
            "material_sha256":material["material_sha256"],
            "blob_sha256":blob["sha256"],
            "plaintext_length":len(body),
            "plaintext_sha256":e.sha256_hex(body),
            "printable_ratio":metrics["printable_ratio"],
            "sustained_printable_071":metrics["sustained_printable_071"],
            "magic_hits":metrics["magic_hits"],
            "structured_json":metrics["structured_json"],
            "structured_071":metrics["structured_071"],
            "letter_count":metrics["letter_count"],
            "digraph_count":metrics["digraph_count"],
            "vowel_ratio":metrics["vowel_ratio"],
            "a04_letter_gate_pass":metrics["a04_letter_gate_pass"],
            "gate_pass":metrics["gate_pass"],
        })
    # A one-byte mutation is a negative diagnostic control, not a search.
    m=by_material[targets[0]["material"]]
    mutated=bytearray(m["_bytes"])
    mutated[0]^=1
    mutated_password=bytes(mutated)
    neg=[]
    for item in targets:
        blob=by_blob[item["blob"]]
        if item["form"]=="sha256_hex_ascii":
            pw=e.sha256_hex(mutated_password).encode("ascii")
        else:
            pw=mutated_password
        raw=e.evp_decrypt(blob["_ct"],blob["_salt"],pw,item["digest"])
        body=e.strict_unpad(raw)
        metrics=e.plaintext_gate(body) if body is not None else None
        neg.append({"blob":item["blob"],"mutated_padding_valid":body is not None,
                    "mutated_gate_pass":bool(metrics and metrics["gate_pass"])})
    report={
      "experiment":"093-padding-event-audit-2026-12-31",
      "agent":"P01",
      "source_experiment":"092-bifid-square-geometry-2026-12-31",
      "question":"Do the two exact padding-valid events contain sustained structured plaintext?",
      "registered_attempts_repeated":2,
      "construction":{"square_sha256":construction["square_sha256"],
                      "rows_lehmer_sha256":construction["geometry_hashes"]["rows_lehmer"]},
      "controls":controls,
      "events":results,
      "one_byte_mutation_negative_control":neg,
      "event_count":len(results),
      "gate_passes":sum(bool(x["gate_pass"]) for x in results),
      "hits":[],
      "interpretation_limit":"Only the two pre-existing padding events were re-run. No additional candidates, keys, ciphers, offsets or masks were searched. Decrypted plaintext bytes are deliberately omitted."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 padding-event-audit: reproduced={len(results)} gate_passes={report['gate_passes']} controls={controls['all_pass']}")
    return 0 if controls["all_pass"] and report["gate_passes"]==0 else 1

if __name__=="__main__":
    raise SystemExit(main())
