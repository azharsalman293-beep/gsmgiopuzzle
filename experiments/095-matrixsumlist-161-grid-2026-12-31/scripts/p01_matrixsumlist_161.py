"""P01 — bounded matrixsumlist census on the recovered 161 source tokens.

This is an explicitly labeled hypothesis test: 161 = 7*23, and the creator
named matrixsumlist and 23/7 in the final instruction. No zeroing, reinsertion,
modulus, cipher, text decoding, or key derivation is attempted.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"experiments/094-hint161-transcription-2026-12-31/results/p01_hint161_transcription_summary.json"
OUT=EXP/"results"/"p01_matrixsumlist_161_report.json"
EXPECTED_SHA="f57865d4211d8541c5e6b9b3fe72831e64d7fa81d57137d928ea39b7baa5d2fc"

def is_prime(n):
    if n<2:return False
    d=2
    while d*d<=n:
        if n%d==0:return False
        d+=1
    return True

def matrix_row_major(values,rows,cols):
    if rows*cols!=len(values):
        raise ValueError("matrix dimensions do not fit token count")
    return [values[r*cols:(r+1)*cols] for r in range(rows)]

def summarize(name,matrix):
    rows=len(matrix);cols=len(matrix[0])
    row_sums=[sum(row) for row in matrix]
    col_sums=[sum(matrix[r][c] for r in range(rows)) for c in range(cols)]
    total=sum(map(sum,matrix))
    return {
      "name":name,"rows":rows,"columns":cols,
      "row_sums":row_sums,"column_sums":col_sums,
      "row_sum_total":sum(row_sums),"column_sum_total":sum(col_sums),
      "matrix_total":total,
      "row_prime_sums":[{"index_1based":i+1,"sum":v} for i,v in enumerate(row_sums) if is_prime(v)],
      "column_prime_sums":[{"index_1based":i+1,"sum":v} for i,v in enumerate(col_sums) if is_prime(v)],
      "row_equal_479_484":[{"index_1based":i+1,"sum":v} for i,v in enumerate(row_sums) if v in (479,484)],
      "column_equal_479_484":[{"index_1based":i+1,"sum":v} for i,v in enumerate(col_sums) if v in (479,484)],
      "sum_conservation":sum(row_sums)==sum(col_sums)==total,
    }

def main():
    source=json.loads(SOURCE.read_text(encoding="utf-8"))
    tokens=source["tokens"]
    joined="".join(tokens)
    digest=hashlib.sha256(joined.encode("ascii")).hexdigest()
    if len(tokens)!=161 or digest!=EXPECTED_SHA:
        raise AssertionError("source transcription count/hash mismatch")
    if not all(len(t)==8 and set(t)<={"0","1"} and t[-3:]=="110" for t in tokens):
        raise AssertionError("source token format/low-bit control failed")
    values=[int(t[:5],2) for t in tokens]
    byte_values=[int(t,2) for t in tokens]
    matrices=[
      summarize("7x23_row_major_top5",matrix_row_major(values,7,23)),
      summarize("23x7_row_major_top5",matrix_row_major(values,23,7)),
    ]
    # The low 3 bits are constant 110, so each byte is 8*top5+6.
    # Check the exact affine relation for every possible row/column sum.
    affine_checks=[]
    for m in matrices:
      for axis,key in (("rows","row_sums"),("columns","column_sums")):
        sums=m[key]
        lengths=23 if (m["rows"],m["columns"])==(7,23) and axis=="rows" else 7 if axis=="rows" else m["rows"]
        expected=[8*x+6*lengths for x in sums]
        affine_checks.append({"matrix":m["name"],"axis":axis,
                              "top5_sums":sums,"byte_sums":expected,
                              "affine_relation_verified":all(b==8*v+6*lengths for v,b in zip(sums,expected))})
    report={
      "experiment":"095-matrixsumlist-161-grid-2026-12-31",
      "status":"HYPOTHESIS_CENSUS_ONLY",
      "source_transcription_sha256":digest,
      "token_count":len(tokens),
      "top5_value_range":[min(values),max(values)],
      "top5_total":sum(values),
      "byte_value_total":sum(byte_values),
      "fixed_low3_bits":"110",
      "matrices":matrices,
      "byte_sum_affine_checks":affine_checks,
      "tested_hypotheses":["7x23 row-major","23x7 row-major","row sums","column sums","prime-valued sums","exact equality to 479 or 484"],
      "not_tested":["prime-position zeroing","prime-value zeroing","reinsertion","modular reductions","character decoding","encryption/decryption","yin-yang split"],
      "interpretation_limit":"161=7*23 and matrixsumlist make these two orientations a bounded hypothesis, not a primary-confirmed layout. Sums are raw top-five-bit numeric values; no fitted transformations are applied."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 matrixsumlist-161: tokens={len(tokens)} matrices={len(matrices)} top5_total={sum(values)} sum_checks={all(x['sum_conservation'] for x in matrices)}")
    return 0 if all(x["sum_conservation"] for x in matrices) and all(x["affine_relation_verified"] for x in affine_checks) else 1

if __name__=="__main__":
    raise SystemExit(main())
