"""P01 — 7 password hashes × 16 XOR-triangle survivors matrix.

The 35 Chain4 blocks contain seven 0x77-marked blocks and 28 unmarked
blocks. The 28 unmarked blocks are reduced by the XOR triangle; Lucas'
theorem gives 16 survivors at C(27,i) odd. Pair those 16 32-byte survivors
with the seven canonical password SHA256 digests to form a 7×16 matrix.
Test cellwise XOR/addition, row/column XOR/sums, and Yin-Yang opposite-end
pair sums/differences. Each resulting 23-value list (7 rows + 16 columns)
is checked against the exact Bitcoin address, with the explicit Chain4
30-byte operand added/subtracted/omitted. No private material is emitted.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
YY_SCRIPT=ROOT/"experiments/098-yinyang-operation-maps-2026-12-31/scripts/p01_yinyang_operation_maps.py"
C04_SCRIPT=ROOT/"experiments/075-digitstream-blobs-2026-11-29/scripts/c04_digitstream_decrypt.py"
OUT=EXP/"results"/"p01_seven_by_sixteen_matrix_report.json"
N=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TOKENS=["matrixsumlist","enter","lastwordsbeforearchichoice","thispassword",
        "matrixsumlist","yourlastcommand","secondanswer"]
TARGET="1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"

def sha(b):return hashlib.sha256(b).hexdigest()
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:raise RuntimeError(f"cannot load {path}")
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
    return m

def bxor(items):
    out=bytearray(32)
    for b in items:
        for i,x in enumerate(b):out[i]^=x
    return bytes(out)

def xor_triangle(items):
    layer=list(items)
    while len(layer)>1:
        layer=[bytes(a^b for a,b in zip(layer[i],layer[i+1]))
               for i in range(len(layer)-1)]
    return layer[0]

def lucas_indices(n):
    return [i for i in range(n) if (i & (n-1))==i]

def cell_value(a,b,operation):
    ai=int.from_bytes(a,"big");bi=int.from_bytes(b,"big")
    if operation=="xor":
        return int.from_bytes(bytes(x^y for x,y in zip(a,b)),"big")%N
    if operation=="add":
        return (ai+bi)%N
    raise ValueError(operation)

def reduce_cells(values,operation):
    if operation=="xor":
        return int.from_bytes(bxor([v.to_bytes(32,"big") for v in values]),"big")%N
    if operation=="sum":
        return sum(values)%N
    raise ValueError(operation)

def yin_yang(values,label,emit):
    # Opposite-end pairs, with center preserved for odd-length row list.
    pairs=[]
    for i in range(len(values)//2):
        a=values[i];b=values[-1-i]
        pairs.append((i,len(values)-1-i,a,b))
    for i,j,a,b in pairs:
        emit(f"{label}_pair{i}_{j}_sum",(a+b)%N)
        emit(f"{label}_pair{i}_{j}_diff",abs(a-b)%N)
    if len(values)%2:
        emit(f"{label}_center",values[len(values)//2])

def main():
    yy=load_module("yy103",YY_SCRIPT)
    values,valid,residues,operand,source=yy.reconstruct()
    marker_indices=source["0x77_block_indices"]
    if marker_indices!=[0,2,3,8,9,12,26] or len(marker_indices)!=7:
        raise AssertionError("Chain4 seven-marker provenance mismatch")
    blocks=[v.to_bytes(32,"big") for v in values]
    unmarked_indices=[i for i in range(35) if i not in set(marker_indices)]
    unmarked=[blocks[i] for i in unmarked_indices]
    if len(unmarked)!=28:raise AssertionError("expected 28 unmarked Chain4 blocks")
    survivor_positions=lucas_indices(28)
    if survivor_positions!=[0,1,2,3,8,9,10,11,16,17,18,19,24,25,26,27]:
        raise AssertionError("Lucas survivor index set mismatch")
    survivors=[unmarked[i] for i in survivor_positions]
    triangle=xor_triangle(unmarked)
    selected_xor=bxor(survivors)
    if triangle!=selected_xor:raise AssertionError("XOR triangle/Lucas identity failed")
    if len(survivors)!=16 or any(not 0<int.from_bytes(b,"big")<N for b in survivors):
        raise AssertionError("survivor scalar domain failure")
    password_hashes=[hashlib.sha256(t.encode("utf-8")).digest() for t in TOKENS]
    if len(password_hashes)!=7 or any(len(h)!=32 for h in password_hashes):
        raise AssertionError("canonical seven-password digest failure")
    canonical_key=bxor(password_hashes)
    # Confirm the canonical password key is consistent with the documented
    # leading bytes without writing the key itself to the report.
    if canonical_key[:4].hex()!="a795de11":
        raise AssertionError("canonical seven-token XOR prefix mismatch")
    matrices=[];candidates=[]
    for cellop in ("xor","add"):
        cells=[[cell_value(h,s,cellop) for s in survivors] for h in password_hashes]
        for reduction in ("xor","sum"):
            rows=[reduce_cells(row,reduction) for row in cells]
            cols=[reduce_cells([cells[i][j] for i in range(7)],reduction)
                  for j in range(16)]
            family=f"cell_{cellop}_reduce_{reduction}"
            matrices.append({"family":family,"row_sum_hashes":[sha(v.to_bytes(32,"big")) for v in rows],
              "column_sum_hashes":[sha(v.to_bytes(32,"big")) for v in cols]})
            raw=[]
            def emit(label,value):raw.append((label,value%N))
            for i,v in enumerate(rows):emit(f"{family}_row{i+1:02d}",v)
            for j,v in enumerate(cols):emit(f"{family}_column{j+1:02d}",v)
            yin_yang(rows,f"{family}_rows_yinyang",emit)
            yin_yang(cols,f"{family}_columns_yinyang",emit)
            for label,value in raw:
                for operand_mode in ("none","plus","minus"):
                    if operand_mode=="none":candidate=value
                    elif operand_mode=="plus":candidate=(value+operand)%N
                    else:candidate=(value-operand)%N
                    if candidate:
                        candidates.append({"label":label,"family":family,
                          "operand_mode":operand_mode,"scalar":candidate})
    c04=load_module("c04_103",C04_SCRIPT)
    oracle=c04.load_oracle()
    controls=c04.run_controls(oracle,c04.build_blobs(c04.rederive_digit_streams()[1]),
                              c04.build_materials(c04.rederive_digit_streams()[0]))
    if not controls.get("all_pass",False):raise AssertionError("C04 controls failed")
    hits=[];invalid=0
    for item in candidates:
        b=item["scalar"].to_bytes(32,"big")
        check=c04.check_scalar(oracle,b)
        if not check["valid_scalar"]:
            invalid+=1
        if check["hits"]:
            hits.append({"label":item["label"],"family":item["family"],
              "operand_mode":item["operand_mode"],"scalar_sha256":sha(b),
              "serialization_hits":[h["serialization"] for h in check["hits"]],
              "targets":[h["target"] for h in check["hits"]]})
    # Candidate scalars are never written; only hashes and match flags survive.
    report={
      "experiment":"103-seven-by-sixteen-matrix-2026-12-31","status":"REPRODUCTION_PASS",
      "target":TARGET,
      "canonical_password_tokens":TOKENS,
      "canonical_password_digest_hashes":[sha(h) for h in password_hashes],
      "canonical_password_xor_key_sha256":sha(canonical_key),
      "chain4":{"plaintext_sha256":source["plaintext_sha256"],
        "selector_sha256":source["selector_sha256"],"marker_block_indices":marker_indices,
        "unmarked_block_indices":unmarked_indices,"unmarked_count":len(unmarked),
        "xor_triangle_survivor_positions_in_unmarked":survivor_positions,
        "survivor_source_block_indices":[unmarked_indices[i] for i in survivor_positions],
        "survivor_hashes":[sha(b) for b in survivors],
        "triangle_result_sha256":sha(triangle),"selected_survivor_xor_sha256":sha(selected_xor),
        "triangle_equals_selected_survivor_xor":triangle==selected_xor},
      "matrix":{"rows":7,"columns":16,"cell_operations":["xor","add"],
        "reductions":["xor","sum"],"yin_yang":"opposite-end pair sum and absolute difference"},
      "matrix_family_reports":matrices,
      "operand_sha256":sha(operand.to_bytes(30,"big")),
      "candidate_count":len(candidates),"invalid_scalar_count":invalid,
      "controls":{"C04_positive_negative_controls_all_pass":True,
                  "canonical_token_xor_prefix":"a795de11",
                  "triangle_identity_pass":True},
      "target_hits":hits,
      "interpretation_limit":"Only the 28 unmarked Chain4 blocks reduced by the exact 28→16 XOR-triangle/Lucas rule, crossed with the seven canonical SHA256 password digests in a 7×16 matrix. Cell XOR/add, row/column XOR/sum, opposite-end pair sums/differences, and +/−/no 30-byte operand were tested. No private key material is emitted."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 seven-by-sixteen: survivors={len(survivors)} candidates={len(candidates)} invalid={invalid} hits={len(hits)} controls=True")
    return 0

if __name__=="__main__":raise SystemExit(main())
