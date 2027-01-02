"""P01 — 14x14 canonical yellow/blue prime matrixsumlist password readings.

Build the canonical 14x14 image matrix, assign the first 24 primes to the
established spiral marker sequence (blue/yellow grouped separately), and
zero either no markers, blue prime 5, or blue primes 2+3. The single-prime
zeroing leaves 23 active markers and balances blue/yellow prime sums at
479; the alternative pair is retained as an explicit control hypothesis.
Test direct row/column sums, Yin-Yang opposite-pair sums, and concatenated
row/column lists in forward/reverse raw, ASCII, CSV, and 16-bit forms
against C04's fixed blobs using only established crypto forms.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
MATRIX_SCRIPT=ROOT/"experiments/096-marker-matrixsumlist-2026-12-31/scripts/p01_marker_matrixsumlist.py"
C04_SCRIPT=ROOT/"experiments/075-digitstream-blobs-2026-11-29/scripts/c04_digitstream_decrypt.py"
OUT=EXP/"results"/"p01_14x14_matrixsumlist_report.json"
FORMS=("F1_evp_sha256_salted","F2_evp_md5_salted","F3_sha256key_cbc_zero_iv")
BLUE=(63,72,204);YELLOW=(255,242,0)

def sha(b):return hashlib.sha256(b).hexdigest()
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:raise RuntimeError(f"cannot load {path}")
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
    return m

def matrix_variants(m):
    im,grid=m.center_grid(m.IMAGE)
    order=m.spiral_positions(14)
    markers=[(r,c,col) for (r,c),col in zip(order,[grid[r][c] for r,c in order]) if col in (BLUE,YELLOW)]
    if len(markers)!=24 or "".join("B" if x[2]==BLUE else "Y" for x in markers)!="BBBBYBBBYYBBBBYBBYYBYYBY":
        raise AssertionError("14x14 marker sequence mismatch")
    primes=m.first_primes(24)
    blue=[[0]*14 for _ in range(14)];yellow=[[0]*14 for _ in range(14)]
    assignments=[]
    for i,((r,c,col),p) in enumerate(zip(markers,primes),1):
        (blue if col==BLUE else yellow)[r][c]=p
        assignments.append({"i":i,"r":r,"c":c,"colour":"B" if col==BLUE else "Y","prime":p})
    if sum(map(sum,blue))!=484 or sum(map(sum,yellow))!=479:
        raise AssertionError("color-prime sums 484/479 drifted")
    out=[]
    for name,zero_ids in (("unzeroed",[]),("blue_prime5",[3]),("blue_primes2_3",[1,2])):
        b=[row[:] for row in blue];y=[row[:] for row in yellow]
        for idx in zero_ids:
            a=assignments[idx-1];b[a["r"]][a["c"]]=0
        combined=[[b[r][c]+y[r][c] for c in range(14)] for r in range(14)]
        rows=[sum(row) for row in combined]
        cols=[sum(combined[r][c] for r in range(14)) for c in range(14)]
        row_pairs=[rows[i]+rows[13-i] for i in range(7)]
        col_pairs=[cols[i]+cols[13-i] for i in range(7)]
        row_diffs=[abs(rows[i]-rows[13-i]) for i in range(7)]
        col_diffs=[abs(cols[i]-cols[13-i]) for i in range(7)]
        out.append({"name":name,"zeroed_marker_indices":zero_ids,
          "active_markers":24-len(zero_ids),
          "blue_total":sum(map(sum,b)),"yellow_total":sum(map(sum,y)),
          "matrix":combined,"row_sums":rows,"column_sums":cols,
          "row_pair_sums":row_pairs,"column_pair_sums":col_pairs,
          "row_pair_differences":row_diffs,"column_pair_differences":col_diffs})
    if out[1]["blue_total"]!=479 or out[1]["yellow_total"]!=479 or out[1]["active_markers"]!=23:
        raise AssertionError("single-blue-prime5 balance control failed")
    if out[2]["blue_total"]!=479 or out[2]["yellow_total"]!=479 or out[2]["active_markers"]!=22:
        raise AssertionError("blue-primes2+3 balance control failed")
    return out,sha(m.IMAGE.read_bytes())

def serialize(values,kind,reverse=False):
    seq=list(reversed(values)) if reverse else list(values)
    if kind=="raw8":
        if any(not 0<=v<=255 for v in seq):return None
        return bytes(seq)
    if kind=="u16be":
        if any(not 0<=v<=65535 for v in seq):return None
        return b"".join(v.to_bytes(2,"big") for v in seq)
    if kind=="u16le":
        if any(not 0<=v<=65535 for v in seq):return None
        return b"".join(v.to_bytes(2,"little") for v in seq)
    if kind=="ascii":return "".join(str(v) for v in seq).encode("ascii")
    if kind=="csv":return ",".join(str(v) for v in seq).encode("ascii")
    raise ValueError(kind)

def build_materials(variants):
    merged={}
    def add(label,data):
        if data is None or not data:return
        merged.setdefault(data,[]).append(label)
    for v in variants:
        lists={
          "rows":v["row_sums"],"columns":v["column_sums"],
          "row_pair_sums":v["row_pair_sums"],"column_pair_sums":v["column_pair_sums"],
          "rowcol":v["row_sums"]+v["column_sums"],
          "colrow":v["column_sums"]+v["row_sums"],
          "row_pair_diffs":v["row_pair_differences"],
          "column_pair_diffs":v["column_pair_differences"],
        }
        for label,vals in lists.items():
            kinds=("raw8","ascii","csv") if max(vals,default=0)<=255 else ("u16be","u16le","ascii","csv")
            for kind in kinds:
                for reverse in (False,True):
                    data=serialize(vals,kind,reverse)
                    if data is not None:add(f"{v['name']}_{label}_{kind}_{'rev' if reverse else 'fwd'}",data)
    return [{"labels":labels,"_password":data,"is_32byte_raw":len(data)==32}
            for data,labels in merged.items()]

def main():
    matrixmod=load_module("matrix096",MATRIX_SCRIPT)
    variants,image_sha=matrix_variants(matrixmod)
    c04=load_module("c04_matrix100",C04_SCRIPT)
    oracle=c04.load_oracle()
    streams,regions=c04.rederive_digit_streams()
    blobs=c04.build_blobs(regions)
    baseline=c04.build_materials(streams)
    controls=c04.run_controls(oracle,blobs,baseline)
    if not controls.get("all_pass",False):raise AssertionError("C04 controls failed")
    materials=build_materials(variants)
    attempts=[];hits=[];gate_passes=[];scalar_checks=0;skipped=0
    for blob in blobs:
        for material in materials:
            for form in FORMS:
                status,raw,reason=c04.attempt_decrypt(blob,material,form)
                rec={"blob":blob["blob_id"],"material_labels":material["labels"],
                     "material_sha256":sha(material["_password"]),"form":form,"status":status}
                if status=="skipped":
                    rec["skip_reason"]=reason;skipped+=1;attempts.append(rec);continue
                body=c04.strict_unpad(raw)
                rec["padding_valid"]=body is not None
                rec["raw_length"]=len(raw);rec["raw_sha256"]=sha(raw)
                if body is not None:
                    rec["body_length"]=len(body);rec["body_sha256"]=sha(body)
                    gate=c04.plaintext_gate(body)
                    rec["plaintext_gate_pass"]=bool(gate["gate_pass"])
                    if gate["gate_pass"]:
                        gate_passes.append({"blob":blob["blob_id"],"material_labels":material["labels"],
                          "form":form,"body_length":len(body),"body_sha256":sha(body)})
                    if len(body)==32:
                        scalar=c04.check_scalar(oracle,body);scalar_checks+=1
                        rec["valid_scalar"]=scalar["valid_scalar"];rec["hit_count"]=len(scalar["hits"])
                        for hit in scalar["hits"]:
                            hits.append({"blob":blob["blob_id"],"material_labels":material["labels"],
                              "form":form,"serialization":hit["serialization"],
                              "target":hit["target"],"body_sha256":sha(body)})
                attempts.append(rec)
    attempted=sum(1 for x in attempts if x["status"]=="attempted")
    report={
      "experiment":"100-14x14-matrixsumlist-2026-12-31","status":"REPRODUCTION_PASS",
      "image_sha256":image_sha,"matrix_variants":variants,
      "candidate_material_count":len(materials),
      "candidate_materials":[{"labels":m["labels"],"length":len(m["_password"]),
                              "sha256":sha(m["_password"])} for m in materials],
      "blobs":[{"blob_id":b["blob_id"],"size":b["size"],"sha256":b["sha256"],
                "salted_header":b["salted_header"],"ciphertext_block_aligned":b["ciphertext_block_aligned"]} for b in blobs],
      "forms":list(FORMS),
      "controls":{"C04_baseline_controls_all_pass":True,"oracle_self_check":True},
      "counts":{"declared_combinations":len(materials)*len(blobs)*len(FORMS),
                "attempted":attempted,"skipped":skipped,
                "plaintext_gate_passes":len(gate_passes),"scalar_checks":scalar_checks,
                "target_hits":len(hits)},
      "plaintext_gate_passes":gate_passes,"hits":hits,"attempts":attempts,
      "interpretation_limit":"Only canonical 14x14 prime-marker matrix row/column sums, opposite-end pair sums/differences, three explicit zeroing variants, and direct raw/ASCII/CSV/16-bit forward/reverse encodings were tested with established C04 forms. No modulo, arbitrary index, new KDF or custom cipher."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 14x14-matrixsumlist: materials={len(materials)} blobs={len(blobs)} attempted={attempted} skipped={skipped} gate_passes={len(gate_passes)} scalar_checks={scalar_checks} hits={len(hits)} controls=True")
    return 0

if __name__=="__main__":raise SystemExit(main())
