"""P01 — index the Architect's last seven words with the 7x5 matrixsumlist.

The transcript's last seven content words before "There are two doors"
are: anomaly revealed as both beginning and end. The 7x5 selector matrix
(after zeroing invalid-x positions) yields seven row sums and five column
sums. Row sums select seven words directly (1-based) or modulo-7 (0-based);
column sums wrap to the same seven-word list using the corresponding base.
Yin-Yang means take both first and last letters of each selected word.
Test only those pair strings and direct concatenations/reversals as
passwords against the fixed C04 blobs with established crypto forms.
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
OUT=EXP/"results"/"p01_architect_yinyang_words_report.json"
WORDS=["anomaly","revealed","as","both","beginning","and","end"]
SOURCE_URL="https://scottmanning.com/content/the-architect-transcript/"
FORMS=("F1_evp_sha256_salted","F2_evp_md5_salted","F3_sha256key_cbc_zero_iv")

def sha(b):return hashlib.sha256(b).hexdigest()
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:raise RuntimeError(f"cannot load {path}")
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
    return m

def make_sequences(words):
    pairs=[w[0]+w[-1] for w in words]
    initials="".join(w[0] for w in words)
    endings="".join(w[-1] for w in words)
    interleaved="".join(pairs)
    return pairs,initials,endings,interleaved

def add_material(merged,label,s):
    b=s.encode("ascii")
    merged.setdefault(b,[]).append(label)

def build_materials(row_sums,col_sums):
    merged={}
    for base in ("one_based","zero_based"):
        if base=="one_based":
            ri=row_sums
            ci=[((v-1)%7)+1 for v in col_sums]
            word_at=lambda ix:WORDS[ix-1]
        else:
            ri=[v%7 for v in row_sums]
            ci=[v%7 for v in col_sums]
            word_at=lambda ix:WORDS[ix]
        for axis,indices in (("rows",ri),("columns",ci)):
            selected=[word_at(i) for i in indices]
            pairs,initials,endings,inter=make_sequences(selected)
            add_material(merged,f"{base}_{axis}_words","".join(selected))
            for i,(w,pair) in enumerate(zip(selected,pairs),1):
                add_material(merged,f"{base}_{axis}_word{i:02d}",w)
                add_material(merged,f"{base}_{axis}_pair{i:02d}",pair)
            add_material(merged,f"{base}_{axis}_initials",initials)
            add_material(merged,f"{base}_{axis}_endings",endings)
            add_material(merged,f"{base}_{axis}_interleaved",inter)
            add_material(merged,f"{base}_{axis}_grouped",initials+endings)
            add_material(merged,f"{base}_{axis}_grouped_reverse",endings+initials)
            add_material(merged,f"{base}_{axis}_interleaved_reverse",inter[::-1])
            add_material(merged,f"{base}_{axis}_pairs_reverse_order","".join(reversed(pairs)))
            add_material(merged,f"{base}_{axis}_pairs_each_reversed","".join(p[::-1] for p in pairs))
        # Both axes together, preserving the matrix row/column order.
        rwords=[WORDS[i-1] for i in ri] if base=="one_based" else [WORDS[i] for i in ri]
        cwords=[WORDS[i-1] for i in ci] if base=="one_based" else [WORDS[i] for i in ci]
        rp,ri0,re0,rinter=make_sequences(rwords)
        cp,ci0,ce0,cinter=make_sequences(cwords)
        add_material(merged,f"{base}_rows_then_columns_interleaved",rinter+cinter)
        add_material(merged,f"{base}_columns_then_rows_interleaved",cinter+rinter)
        add_material(merged,f"{base}_rows_then_columns_grouped",ri0+re0+ci0+ce0)
        add_material(merged,f"{base}_columns_then_rows_grouped",ci0+ce0+ri0+re0)
    # Direct last-seven-word Yin-Yang reading, independent of index list.
    pairs,initials,endings,inter=make_sequences(WORDS)
    add_material(merged,"direct_last7_words", "".join(WORDS))
    add_material(merged,"direct_last7_pairs",inter)
    add_material(merged,"direct_last7_initials",initials)
    add_material(merged,"direct_last7_endings",endings)
    add_material(merged,"direct_last7_grouped",initials+endings)
    add_material(merged,"direct_last7_grouped_reverse",endings+initials)
    add_material(merged,"direct_last7_interleaved_reverse",inter[::-1])
    return [{"labels":labels,"_password":data,"is_32byte_raw":len(data)==32}
            for data,labels in merged.items()]

def main():
    yy=load_module("yinyang_for_101",YINYANG_SCRIPT)
    values,valid,residues,operand,source=yy.reconstruct()
    matrix_values=[residues[i] if valid[i] else 0 for i in range(35)]
    matrix=[matrix_values[i*5:(i+1)*5] for i in range(7)]
    row_sums=[sum(row) for row in matrix]
    col_sums=[sum(matrix[r][c] for r in range(7)) for c in range(5)]
    if row_sums!=[1,6,6,7,7,3,4] or col_sums!=[6,11,7,3,7]:
        raise AssertionError("7x5 matrixsumlist drift")
    materials=build_materials(row_sums,col_sums)
    c04=load_module("c04_architect101",C04_SCRIPT)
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
      "experiment":"101-architect-yinyang-words-2026-12-31",
      "status":"REPRODUCTION_PASS",
      "transcript_source":SOURCE_URL,
      "last_seven_words":WORDS,
      "matrixsumlist":{"rows":matrix,"row_sums":row_sums,"column_sums":col_sums,
                       "total":sum(row_sums),"invalid_x_zeroed":13},
      "index_bases":["one_based","zero_based"],
      "candidate_material_count":len(materials),
      "candidate_materials":[{"labels":m["labels"],"length":len(m["_password"]),
                              "sha256":sha(m["_password"])} for m in materials],
      "blobs":[{"blob_id":b["blob_id"],"size":b["size"],"sha256":b["sha256"],
                "salted_header":b["salted_header"],"ciphertext_block_aligned":b["ciphertext_block_aligned"]} for b in blobs],
      "forms":list(FORMS),
      "controls":{"C04_baseline_controls_all_pass":True,"oracle_self_check":True},
      "counts":{"declared_combinations":len(materials)*len(blobs)*len(FORMS),
                "attempted":attempted,"skipped":skipped,
                "plaintext_gate_passes":len(gates),"scalar_checks":scalar_checks,
                "target_hits":len(hits)},
      "plaintext_gate_passes":gates,"hits":hits,"attempts":attempts,
      "interpretation_limit":"Tests only the seven content words immediately before the Architect's two-door choice, first/last-letter pairs, direct grouped/interleaved sequences, and row/column sum indices under one-based and zero-based conventions. No new KDF, offsets, arbitrary word selection or custom cipher."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 architect-yinyang-words: materials={len(materials)} blobs={len(blobs)} attempted={attempted} skipped={skipped} gates={len(gates)} scalar_checks={scalar_checks} hits={len(hits)} controls=True")
    return 0

if __name__=="__main__":raise SystemExit(main())
