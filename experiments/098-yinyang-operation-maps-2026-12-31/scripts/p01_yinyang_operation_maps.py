"""P01 — four Yin-Yang-symmetric operation maps on Chain4.

The 161-token message decodes the Architect phrase ending "as both
beginning and end". The 35-byte selector has residues 0..4. Interpret
the five scalar-equivalent EC operations as two opposite pairs plus a
central identity: residues (0,4) -> (+G,-G), residues (1,3) -> (2P,P/2),
and residue 2 -> P. Only the four pair-order-preserving mappings are
tested. The two input filters are all 35 blocks or the 22 blocks whose
values are valid secp256k1 x-coordinates (13 zeroed); operand choices are
none, +operand, -operand. Total 4*2*3=24 exact candidates.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
CHAIN4_SCRIPT=ROOT/"experiments/097-chain4-reconstruction-2026-12-31/scripts/p01_chain4_reconstruction.py"
ORACLE_SCRIPT=ROOT/"experiments/074-oracle-recheck-2026-11-29/scripts/oracle_verified.py"
OUT=EXP/"results"/"p01_yinyang_operation_maps_report.json"
EXPECTED_PT_SHA="e4269ed5fbb202a81e5e1aa6b5190fdd1ea126b2c8547ea7cdbdf45387ea135b"
EXPECTED_SELECTOR_SHA="3d93078c454bacb3a96c046f44053d18b99cfb8932579a4756e6417fa5f1dd20"
TARGET="1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"
P=int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F",16)
N=int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141",16)
INV2=pow(2,-1,N)

def sha(b):return hashlib.sha256(b).hexdigest()

def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:raise RuntimeError(f"cannot load {path}")
    mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod;spec.loader.exec_module(mod)
    return mod

def valid_x(x):
    if x>=P:return False
    rhs=(pow(x,3,P)+7)%P
    return rhs==0 or pow(rhs,(P-1)//2,P)==1

def reconstruct():
    c4=load_module("chain4_repro",CHAIN4_SCRIPT)
    cosmic=c4.COSMIC.read_bytes()
    eb2=cosmic[64:66]
    mystery=cosmic[158:1327][:-1]
    blob=bytes(v^c4.MASK[i%8] for i,v in enumerate(mystery))
    if blob[:8]!=b"Salted__" or blob[8:16].hex()!="5bbd88ac32481bca":
        raise AssertionError("Chain4 Salted__ control failed")
    password=c4.EC+c4.ES+eb2
    key,iv=c4.evp_bytes_to_key(password,blob[8:16])
    from cryptography.hazmat.primitives.ciphers import Cipher,algorithms,modes
    dec=Cipher(algorithms.AES(key),modes.CBC(iv)).decryptor()
    padded=dec.update(blob[16:])+dec.finalize()
    pad=padded[-1]
    if not 1<=pad<=16 or padded[-pad:]!=bytes([pad])*pad:
        raise AssertionError("Chain4 padding invalid")
    plaintext=padded[:-pad]
    if len(plaintext)!=1151 or sha(plaintext)!=EXPECTED_PT_SHA:
        raise AssertionError("Chain4 plaintext hash mismatch")
    if plaintext[0:1]!=b"+":
        raise AssertionError("Chain4 '+' instruction missing")
    operand=plaintext[1:31]
    blocks=[plaintext[31+i*32:31+(i+1)*32] for i in range(35)]
    if len(operand)!=30 or len(blocks)!=35 or any(len(b)!=32 for b in blocks):
        raise AssertionError("Chain4 layout mismatch")
    values=[int.from_bytes(b,"big") for b in blocks]
    if not all(0<v<N for v in values):
        raise AssertionError("one or more Chain4 blocks not valid scalars")
    valid=[valid_x(v) for v in values]
    if sum(valid)!=22:
        raise AssertionError(f"valid-x filter count {sum(valid)} != 22")
    c4sel=load_module("chain4_selector",CHAIN4_SCRIPT)
    selector,meta=c4sel.build_selector(c4sel.load_j04())
    if len(selector)!=35 or sha(selector)!=EXPECTED_SELECTOR_SHA:
        raise AssertionError("35-byte selector hash mismatch")
    return values,valid,[v%5 for v in selector],int.from_bytes(operand,"big"),{
        "plaintext_sha256":sha(plaintext),"selector_sha256":sha(selector),
        "valid_x_count":sum(valid),"invalid_x_count":len(valid)-sum(valid),
        "0x77_block_indices":[i for i,b in enumerate(blocks) if b"\x77" in b],
        "selector_residue_counts":{str(i):[v%5 for v in selector].count(i) for i in range(5)},
        "odd_stream_leftover":meta["leftover"]
    }

def transform(s,r,mapping):
    op=mapping[r]
    if op=="P":return s
    if op=="P+G":return (s+1)%N
    if op=="P-G":return (s-1)%N
    if op=="2P":return (2*s)%N
    if op=="P/2":return (s*INV2)%N
    raise ValueError(op)

def main():
    values,valid,residues,operand,source=reconstruct()
    oracle=load_module("oracle_verified",ORACLE_SCRIPT)
    selfcheck=oracle.self_check()
    if not selfcheck.get("all_pass",False):
        raise AssertionError("verified address oracle self-check failed")
    mappings=[
      {"id":"Y1","r0":"P+G","r4":"P-G","r1":"2P","r3":"P/2","r2":"P"},
      {"id":"Y2","r0":"P-G","r4":"P+G","r1":"2P","r3":"P/2","r2":"P"},
      {"id":"Y3","r0":"P+G","r4":"P-G","r1":"P/2","r3":"2P","r2":"P"},
      {"id":"Y4","r0":"P-G","r4":"P+G","r1":"P/2","r3":"2P","r2":"P"},
    ]
    filters=("all35","valid_x22_zero_invalid")
    operand_modes=("none","plus","minus")
    # Candidate matrixsumlist: 7x5 selector residues, with invalid-x
    # positions zeroed as the creator explicitly hinted that some values
    # must be zeroed. Row/column end-pairs are the literal Yin-Yang read.
    matrix_values=[residues[i] if valid[i] else 0 for i in range(35)]
    selector_matrix=[matrix_values[i*5:(i+1)*5] for i in range(7)]
    row_sums=[sum(row) for row in selector_matrix]
    col_sums=[sum(selector_matrix[r][col] for r in range(7)) for col in range(5)]
    row_pairs=[{"pair":[i+1,7-i],"sum":row_sums[i]+row_sums[6-i],
                "difference":abs(row_sums[i]-row_sums[6-i])} for i in range(3)]
    col_pairs=[{"pair":[i+1,5-i],"sum":col_sums[i]+col_sums[4-i],
                "difference":abs(col_sums[i]-col_sums[4-i])} for i in range(2)]
    matrixsumlist={
      "rows":selector_matrix,"row_sums":row_sums,"column_sums":col_sums,
      "total":sum(row_sums),"row_pair_yinyang":row_pairs,
      "column_pair_yinyang":col_pairs,"center_row":row_sums[3],
      "center_column":col_sums[2],
      "sum_conservation":sum(row_sums)==sum(col_sums)==sum(matrix_values)
    }
    if not matrixsumlist["sum_conservation"]:
        raise AssertionError("7x5 selector matrix sum conservation failed")
    attempts=[]
    hits=[]
    for m in mappings:
        mapping={0:m["r0"],1:m["r1"],2:m["r2"],3:m["r3"],4:m["r4"]}
        for filt in filters:
            selected=[i for i in range(35) if filt=="all35" or valid[i]]
            if filt=="valid_x22_zero_invalid" and len(selected)!=22:
                raise AssertionError("valid-x filter selection drift")
            for om in operand_modes:
                total=sum(transform(values[i],residues[i],mapping) for i in selected)%N
                if om=="plus":candidate=(total+operand)%N
                elif om=="minus":candidate=(total-operand)%N
                else:candidate=total
                if candidate==0:
                    attempts.append({"mapping":m["id"],"filter":filt,"operand":om,
                                     "selected_blocks":len(selected),"candidate_valid":False,
                                     "candidate_sha256":None,"compressed_match":False,
                                     "uncompressed_match":False})
                    continue
                comp=oracle.address_from_scalar(candidate,compressed=True)
                uncomp=oracle.address_from_scalar(candidate,compressed=False)
                cm=comp==TARGET;um=uncomp==TARGET
                item={"mapping":m["id"],"filter":filt,"operand":om,
                      "selected_blocks":len(selected),"candidate_valid":True,
                      "candidate_sha256":sha(candidate.to_bytes(32,"big")),
                      "compressed_match":cm,"uncompressed_match":um}
                attempts.append(item)
                if cm or um:hits.append(item)
    if len(attempts)!=24:
        raise AssertionError(f"attempt count {len(attempts)} != 24")
    report={
      "experiment":"098-yinyang-operation-maps-2026-12-31",
      "status":"REPRODUCTION_PASS",
      "question":"Do the four Yin-Yang-pair-preserving maps of the 5 selector residues, applied to Chain4's 35 blocks, yield the target scalar?",
      "source":source,
      "mapping_family":mappings,
      "matrixsumlist_after_invalid_x_zeroing":matrixsumlist,
      "filters":list(filters),
      "operand_modes":list(operand_modes),
      "declared_attempts":24,
      "executed_attempts":len(attempts),
      "oracle_self_check":{"passed":True},
      "attempts":attempts,
      "hits":hits,
      "hit_count":len(hits),
      "interpretation_limit":"Only the four pair-preserving maps around central residue 2, the two stated block filters, and none/plus/minus operand were tested. No arbitrary permutation, offset, point-lift y-sign sweep, or alternative arithmetic was searched."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 yinyang-operation-maps: attempts={len(attempts)} valid_x=22 hits={len(hits)} oracle=True")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
