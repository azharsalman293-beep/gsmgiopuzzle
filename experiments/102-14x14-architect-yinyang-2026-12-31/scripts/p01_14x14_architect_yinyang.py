"""P01 — 14x14 matrix Yin-Yang pair sums index the Architect's last 14 words.

Canonical 14x14 yellow/blue prime matrix, blue-prime5 zeroing (23 active
markers; both colors sum 479). Pair opposite row sums and opposite column
sums to produce 14 numbers. Index the Architect's last 14 words with
one-based modulo14 (primary; source hints use 1-indexed positions) and
zero-based modulo14 (control). Yin-Yang means take each selected word's
first and last letters. Test only these strings and direct serializations
against the fixed C04 blobs using established forms.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
MATRIX100_SCRIPT=ROOT/"experiments/100-14x14-matrixsumlist-2026-12-31/scripts/p01_14x14_matrixsumlist.py"
C04_SCRIPT=ROOT/"experiments/075-digitstream-blobs-2026-11-29/scripts/c04_digitstream_decrypt.py"
OUT=EXP/"results"/"p01_14x14_architect_yinyang_report.json"
WORDS14=["fundamental","flaw","is","ultimately","expressed","and","the",
         "anomaly","revealed","as","both","beginning","and","end"]
SOURCE_URL="https://scottmanning.com/content/the-architect-transcript/"
FORMS=("F1_evp_sha256_salted","F2_evp_md5_salted","F3_sha256key_cbc_zero_iv")

def sha(b):return hashlib.sha256(b).hexdigest()
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:raise RuntimeError(f"cannot load {path}")
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
    return m

def add(merged,label,text):
    b=text.encode("ascii")
    merged.setdefault(b,[]).append(label)

def sequences(words,label,merged):
    pairs=[w[0]+w[-1] for w in words]
    initials="".join(w[0] for w in words)
    endings="".join(w[-1] for w in words)
    inter="".join(pairs)
    add(merged,f"{label}_words","".join(words))
    for i,(w,p) in enumerate(zip(words,pairs),1):
        add(merged,f"{label}_word{i:02d}",w)
        add(merged,f"{label}_pair{i:02d}",p)
    add(merged,f"{label}_initials",initials)
    add(merged,f"{label}_endings",endings)
    add(merged,f"{label}_interleaved",inter)
    add(merged,f"{label}_grouped",initials+endings)
    add(merged,f"{label}_grouped_reverse",endings+initials)
    add(merged,f"{label}_interleaved_reverse",inter[::-1])
    add(merged,f"{label}_pairs_reverse_order","".join(reversed(pairs)))
    add(merged,f"{label}_pairs_each_reversed","".join(p[::-1] for p in pairs))
    return pairs,initials,endings,inter

def build_materials(row_sums,col_sums,row_pair_sums,col_pair_sums):
    merged={}
    for base in ("one_based_mod14","zero_based_mod14"):
        if base=="one_based_mod14":
            idx=lambda vals:[(v-1)%14 for v in vals]
        else:
            idx=lambda vals:[v%14 for v in vals]
        streams={
          "direct_rows":idx(row_sums),
          "direct_columns":idx(col_sums),
          "paired_rows":idx(row_pair_sums),
          "paired_columns":idx(col_pair_sums)
        }
        selected={}
        for label,indices in streams.items():
            words=[WORDS14[i] for i in indices]
            selected[label]=words
            sequences(words,f"{base}_{label}",merged)
        for kind in ("direct","paired"):
            rw=selected[f"{kind}_rows"]
            cw=selected[f"{kind}_columns"]
            rp,ri,re,rint=sequences(rw,f"{base}_{kind}_rows",merged)
            cp,ci,ce,cint=sequences(cw,f"{base}_{kind}_columns",merged)
            add(merged,f"{base}_{kind}_rows_then_columns_interleaved",rint+cint)
            add(merged,f"{base}_{kind}_columns_then_rows_interleaved",cint+rint)
            add(merged,f"{base}_{kind}_rows_then_columns_grouped",ri+re+ci+ce)
            add(merged,f"{base}_{kind}_columns_then_rows_grouped",ci+ce+ri+re)
    # Direct 14-word and 14-pair controls.
    sequences(WORDS14,"direct_last14",merged)
    return [{"labels":labels,"_password":data,"is_32byte_raw":len(data)==32}
            for data,labels in merged.items()]

def main():
    m100=load_module("matrixsumlist100",MATRIX100_SCRIPT)
    variants,image_sha=m100.matrix_variants(load_module("matrix096",ROOT/"experiments/096-marker-matrixsumlist-2026-12-31/scripts/p01_marker_matrixsumlist.py"))
    v=next(x for x in variants if x["name"]=="blue_prime5")
    if v["active_markers"]!=23 or v["blue_total"]!=479 or v["yellow_total"]!=479:
        raise AssertionError("primary 23-marker balanced matrix control failed")
    row_pairs=v["row_pair_sums"]
    col_pairs=v["column_pair_sums"]
    if row_pairs!=[27,110,96,132,210,246,137] or col_pairs!=[20,65,128,157,173,139,276]:
        raise AssertionError("14x14 Yin-Yang pair-sum list drift")
    materials=build_materials(v["row_sums"],v["column_sums"],row_pairs,col_pairs)
    c04=load_module("c04_architect102",C04_SCRIPT)
    oracle=c04.load_oracle()
    streams,regions=c04.rederive_digit_streams()
    blobs=c04.build_blobs(regions)
    baseline=c04.build_materials(streams)
    controls=c04.run_controls(oracle,blobs,baseline)
    if not controls.get("all_pass",False):raise AssertionError("C04 controls failed")
    attempts=[];hits=[];gates=[];scalar_checks=0;skipped=0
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
                        gates.append({"blob":blob["blob_id"],"labels":material["labels"],
                                      "form":form,"length":len(body),"sha256":sha(body)})
                    if len(body)==32:
                        check=c04.check_scalar(oracle,body);scalar_checks+=1
                        rec["valid_scalar"]=check["valid_scalar"];rec["hit_count"]=len(check["hits"])
                        for hit in check["hits"]:
                            hits.append({"blob":blob["blob_id"],"labels":material["labels"],
                              "form":form,"serialization":hit["serialization"],
                              "target":hit["target"],"body_sha256":sha(body)})
                attempts.append(rec)
    attempted=sum(1 for a in attempts if a["status"]=="attempted")
    report={
      "experiment":"102-14x14-architect-yinyang-2026-12-31","status":"REPRODUCTION_PASS",
      "transcript_source":SOURCE_URL,"last_14_words":WORDS14,
      "matrix":{"image_sha256":image_sha,"zeroing":"blue_prime5",
                "active_markers":v["active_markers"],"blue_total":v["blue_total"],
                "yellow_total":v["yellow_total"],"row_sums":v["row_sums"],
                "column_sums":v["column_sums"],"row_pair_sums":row_pairs,
                "column_pair_sums":col_pairs},
      "indexing":{"primary":"one_based_mod14","control":"zero_based_mod14",
                  "streams_tested":["direct_row_sums","direct_column_sums","opposite_end_row_pair_sums","opposite_end_column_pair_sums"]},
      "candidate_material_count":len(materials),
      "candidate_materials":[{"labels":m["labels"],"length":len(m["_password"]),
                              "sha256":sha(m["_password"])} for m in materials],
      "blobs":[{"blob_id":b["blob_id"],"size":b["size"],"sha256":b["sha256"],
                "salted_header":b["salted_header"],"ciphertext_block_aligned":b["ciphertext_block_aligned"]} for b in blobs],
      "forms":list(FORMS),
      "controls":{"C04_baseline_controls_all_pass":True,"oracle_self_check":True},
      "counts":{"declared_combinations":len(materials)*len(blobs)*len(FORMS),
                "attempted":attempted,"skipped":skipped,"plaintext_gate_passes":len(gates),
                "scalar_checks":scalar_checks,"target_hits":len(hits)},
      "plaintext_gate_passes":gates,"hits":hits,"attempts":attempts,
      "interpretation_limit":"Tests direct row/column sums and opposite-end pair sums as 1-based/zero-based modulo-14 indices into the Architect's last 14 words, then first/last-letter readings and direct concatenations. No pair differences, other word windows, new KDF, arbitrary offsets or custom cipher."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 14x14-architect-yinyang: materials={len(materials)} blobs={len(blobs)} attempted={attempted} skipped={skipped} gates={len(gates)} scalar_checks={scalar_checks} hits={len(hits)} controls=True")
    return 0

if __name__=="__main__":raise SystemExit(main())
