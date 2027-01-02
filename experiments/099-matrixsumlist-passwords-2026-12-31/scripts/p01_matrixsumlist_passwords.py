"""P01 — bounded matrixsumlist/password readings from the 7x5 selector matrix.

The matrix is the 35 selector residues mod5, arranged 7x5; positions
aligned to the 13 invalid Chain4 x-coordinates are zeroed. Seven rows
naturally correspond to the Architect's seven intertwined passwords and
five columns to five operations. "As both beginning and end" licenses
forward/reverse readings only. Row vectors, row/column sums, pair sums,
and their literal byte/ASCII/CSV serializations are tested against the
fixed C04 blob set with established crypto forms and controls.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
YINYANG_SCRIPT=ROOT/"experiments/098-yinyang-operation-maps-2026-12-31/scripts/p01_yinyang_operation_maps.py"
C04_SCRIPT=ROOT/"experiments/075-digitstream-blobs-2026-11-29/scripts/c04_digitstream_decrypt.py"
OUT=EXP/"results"/"p01_matrixsumlist_passwords_report.json"
FORMS=("F1_evp_sha256_salted","F2_evp_md5_salted","F3_sha256key_cbc_zero_iv")

def sha(b):return hashlib.sha256(b).hexdigest()
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:raise RuntimeError(f"cannot load {path}")
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
    return m

def build_candidates(matrix,row_sums,col_sums,row_pairs,col_pairs):
    raw=[]
    def add(label,data):
        if not data:return
        raw.append((label,bytes(data)))
    def seq(label,values):
        b=bytes(values)
        a="".join(str(v) for v in values).encode("ascii")
        csv=",".join(str(v) for v in values).encode("ascii")
        for suffix,data in (("raw",b),("raw_rev",b[::-1]),
                            ("ascii",a),("ascii_rev",a[::-1]),
                            ("csv",csv),("csv_rev",csv[::-1])):
            add(f"{label}_{suffix}",data)
    # Seven rows are seven candidate password strands; read each from both ends.
    for i,row in enumerate(matrix,1):
        seq(f"row{i:02d}",row)
    # Matrixsumlist: seven row sums and five column sums.
    seq("row_sums",row_sums)
    seq("column_sums",col_sums)
    # Yin-Yang paired sums: end pairs plus center.
    seq("row_pair_sums",row_pairs)
    seq("column_pair_sums",col_pairs)
    seq("all_pair_sums",row_pairs+col_pairs)
    # The full 7x5 matrix as a row-major strand.
    flat=[v for row in matrix for v in row]
    add("matrix_flat_raw",bytes(flat))
    add("matrix_flat_raw_rev",bytes(flat)[::-1])
    add("matrix_flat_ascii","".join(str(v) for v in flat).encode("ascii"))
    add("matrix_flat_ascii_rev","".join(str(v) for v in flat)[::-1].encode("ascii"))
    # Deduplicate identical byte passwords, retaining all provenance labels.
    merged={}
    for label,data in raw:
        merged.setdefault(data,[]).append(label)
    return [{"labels":labels,"_password":data,"is_32byte_raw":len(data)==32}
            for data,labels in merged.items()]

def main():
    yy=load_module("yinyang_for_099",YINYANG_SCRIPT)
    values,valid,residues,operand,source=yy.reconstruct()
    matrix_values=[residues[i] if valid[i] else 0 for i in range(35)]
    matrix=[matrix_values[i*5:(i+1)*5] for i in range(7)]
    row_sums=[sum(row) for row in matrix]
    col_sums=[sum(matrix[r][c] for r in range(7)) for c in range(5)]
    row_pairs=[row_sums[i]+row_sums[6-i] for i in range(3)]+[row_sums[3]]
    col_pairs=[col_sums[0]+col_sums[4],col_sums[1]+col_sums[3],col_sums[2]]
    if sum(row_sums)!=sum(col_sums) or sum(row_sums)!=34:
        raise AssertionError("matrixsumlist control drift")
    c04=load_module("c04_matrixsumlist",C04_SCRIPT)
    oracle=c04.load_oracle()
    streams,regions=c04.rederive_digit_streams()
    blobs=c04.build_blobs(regions)
    baseline_materials=c04.build_materials(streams)
    controls=c04.run_controls(oracle,blobs,baseline_materials)
    if not controls.get("all_pass",False):
        raise AssertionError("C04 crypto/oracle controls failed")
    materials=build_candidates(matrix,row_sums,col_sums,row_pairs,col_pairs)
    attempts=[];hits=[];gate_passes=[];scalar_checks=0;skipped=0
    for blob in blobs:
        for material in materials:
            for form in FORMS:
                status,raw,reason=c04.attempt_decrypt(blob,material,form)
                rec={"blob":blob["blob_id"],"material_labels":material["labels"],
                     "material_sha256":sha(material["_password"]),"form":form,
                     "status":status}
                if status=="skipped":
                    rec["skip_reason"]=reason;skipped+=1;attempts.append(rec);continue
                body=c04.strict_unpad(raw)
                rec["padding_valid"]=body is not None
                rec["raw_length"]=len(raw)
                rec["raw_sha256"]=sha(raw)
                if body is not None:
                    rec["body_length"]=len(body);rec["body_sha256"]=sha(body)
                    gate=c04.plaintext_gate(body)
                    rec["plaintext_gate_pass"]=bool(gate["gate_pass"])
                    rec["structured_071_pass"]=bool(gate["structured_071"])
                    rec["a04_letter_gate_pass"]=bool(gate["a04_letter_gate_pass"])
                    if gate["gate_pass"]:
                        gate_passes.append({"blob":blob["blob_id"],
                          "material_labels":material["labels"],"form":form,
                          "body_length":len(body),"body_sha256":sha(body)})
                    if len(body)==32:
                        scalar=c04.check_scalar(oracle,body);scalar_checks+=1
                        rec["valid_scalar"]=scalar["valid_scalar"]
                        rec["hit_count"]=len(scalar["hits"])
                        for hit in scalar["hits"]:
                            hits.append({"blob":blob["blob_id"],
                              "material_labels":material["labels"],"form":form,
                              "serialization":hit["serialization"],
                              "target":hit["target"],"body_sha256":sha(body)})
                attempts.append(rec)
    attempted=sum(1 for x in attempts if x["status"]=="attempted")
    report={
      "experiment":"099-matrixsumlist-passwords-2026-12-31",
      "status":"REPRODUCTION_PASS",
      "matrix":{"rows":matrix,"row_sums":row_sums,"column_sums":col_sums,
                "row_pair_sums":row_pairs,"column_pair_sums":col_pairs,
                "total":sum(row_sums),"active_x_blocks":sum(valid),
                "zeroed_x_blocks":len(valid)-sum(valid)},
      "candidate_material_count":len(materials),
      "candidate_materials":[{"labels":m["labels"],"length":len(m["_password"]),
                              "sha256":sha(m["_password"])} for m in materials],
      "blobs":[{"blob_id":b["blob_id"],"size":b["size"],"sha256":b["sha256"],
                "salted_header":b["salted_header"],
                "ciphertext_block_aligned":b["ciphertext_block_aligned"]} for b in blobs],
      "forms":list(FORMS),
      "controls":{"C04_baseline_controls_all_pass":True,
                  "oracle_self_check":True},
      "counts":{"declared_combinations":len(materials)*len(blobs)*len(FORMS),
                "attempted":attempted,"skipped":skipped,
                "plaintext_gate_passes":len(gate_passes),
                "scalar_checks":scalar_checks,"target_hits":len(hits)},
      "plaintext_gate_passes":gate_passes,
      "hits":hits,
      "attempts":attempts,
      "interpretation_limit":"Tests only direct row strands, row/column sum lists, Yin-Yang pair sums, flattened matrix and forward/reverse/raw/ASCII/CSV serializations with established C04 forms. No extra KDF, offset, modulus, padding, or arbitrary word transformations."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 matrixsumlist-passwords: materials={len(materials)} blobs={len(blobs)} attempted={attempted} skipped={skipped} gate_passes={len(gate_passes)} scalar_checks={scalar_checks} hits={len(hits)} controls=True")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
