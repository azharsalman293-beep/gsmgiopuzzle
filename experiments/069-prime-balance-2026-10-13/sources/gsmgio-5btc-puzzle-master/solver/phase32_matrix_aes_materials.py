"""Experiment 105: use the exact 549 Experiment-103 matrix scalars as AES materials.

Reconstructs the documented 7x16 candidates from Chain4 and checks the
Experiment-103 C04 crypto controls before testing those candidates against
the omitted Phase-3.2 AES blob. No candidate scalar or decrypted plaintext
is written to the report.
"""
from __future__ import annotations
import hashlib, importlib.util, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
SOLVER = Path(__file__).resolve().parent
YY_SCRIPT = ROOT / "experiments/098-yinyang-operation-maps-2026-12-31/scripts/p01_yinyang_operation_maps.py"
C04_SCRIPT = ROOT / "experiments/075-digitstream-blobs-2026-11-29/scripts/c04_digitstream_decrypt.py"
OUT = SOLVER / "phase32_matrix_aes_materials.json"
TOKENS = ["matrixsumlist","enter","lastwordsbeforearchichoice","thispassword",
          "matrixsumlist","yourlastcommand","secondanswer"]
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

def sha(b): return hashlib.sha256(b).hexdigest()
def load_module(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None: raise RuntimeError(f"cannot load {path}")
    m=importlib.util.module_from_spec(spec); sys.modules[name]=m; spec.loader.exec_module(m)
    return m

def bxor(items):
    out=bytearray(32)
    for b in items:
        for i,x in enumerate(b): out[i]^=x
    return bytes(out)

def lucas_indices(n): return [i for i in range(n) if (i & (n-1))==i]
def cell_value(a,b,op):
    ai=int.from_bytes(a,"big"); bi=int.from_bytes(b,"big")
    return int.from_bytes(bytes(x^y for x,y in zip(a,b)),"big")%N if op=="xor" else (ai+bi)%N
def reduce_cells(vals,op):
    return int.from_bytes(bxor([v.to_bytes(32,"big") for v in vals]),"big")%N if op=="xor" else sum(vals)%N

def matrix_scalars():
    yy=load_module("yy105",YY_SCRIPT)
    values, valid, residues, operand, source=yy.reconstruct()
    marker=source["0x77_block_indices"]
    if marker != [0,2,3,8,9,12,26]: raise AssertionError("Chain4 marker positions drifted")
    blocks=[v.to_bytes(32,"big") for v in values]
    unmarked=[blocks[i] for i in range(35) if i not in set(marker)]
    if len(unmarked)!=28: raise AssertionError("expected 28 unmarked Chain4 blocks")
    pos=lucas_indices(28)
    expected=[0,1,2,3,8,9,10,11,16,17,18,19,24,25,26,27]
    if pos!=expected: raise AssertionError("Lucas survivor indices drifted")
    survivors=[unmarked[i] for i in pos]
    triangle=list(unmarked)
    while len(triangle)>1:
        triangle=[bytes(a^b for a,b in zip(triangle[i],triangle[i+1]))
                  for i in range(len(triangle)-1)]
    if triangle[0] != __import__("functools").reduce(lambda a,b:bytes(x^y for x,y in zip(a,b)), survivors):
        raise AssertionError("XOR-triangle survivor identity failed")
    hashes=[hashlib.sha256(t.encode()).digest() for t in TOKENS]
    if bxor(hashes)[:4].hex()!="a795de11": raise AssertionError("canonical token XOR control failed")
    candidates=[]
    def emit(label,v):
        if 0 < v%N < N: candidates.append((label,(v%N).to_bytes(32,"big")))
    for cop in ("xor","add"):
        cells=[[cell_value(h,s,cop) for s in survivors] for h in hashes]
        for red in ("xor","sum"):
            rows=[reduce_cells(row,red) for row in cells]
            cols=[reduce_cells([cells[i][j] for i in range(7)],red) for j in range(16)]
            fam=f"cell_{cop}_reduce_{red}"
            for i,v in enumerate(rows): emit(f"{fam}_row{i+1}",v)
            for j,v in enumerate(cols): emit(f"{fam}_column{j+1}",v)
            for label,vals in ((fam+"_rows",rows),(fam+"_cols",cols)):
                for i in range(len(vals)//2):
                    a,b=vals[i],vals[-1-i]
                    emit(f"{label}_pair{i}_sum",(a+b)%N)
                    emit(f"{label}_pair{i}_diff",abs(a-b)%N)
                if len(vals)%2: emit(f"{label}_center",vals[len(vals)//2])
            # Operand modes are applied to each 23-value row/column output and YY output.
            base=[]
            base.extend((f"{fam}_row{i+1}",v) for i,v in enumerate(rows))
            base.extend((f"{fam}_column{j+1}",v) for j,v in enumerate(cols))
            for label,vals in ((fam+"_rows",rows),(fam+"_cols",cols)):
                for i in range(len(vals)//2):
                    a,b=vals[i],vals[-1-i]
                    base.append((f"{label}_pair{i}_sum",(a+b)%N))
                    base.append((f"{label}_pair{i}_diff",abs(a-b)%N))
                if len(vals)%2: base.append((f"{label}_center",vals[len(vals)//2]))
            for label,v in base:
                emit(label+"_operand_none",v)
                emit(label+"_operand_plus",(v+operand)%N)
                emit(label+"_operand_minus",(v-operand)%N)
    # Match the exact 549-candidate construction from Experiment 103.
    if len(candidates)!=549: raise AssertionError(f"candidate count {len(candidates)} != 549")
    return candidates, source

def main():
    base=load_module("aesbase105",SOLVER/"phase32_final_aes_rebuild.py")
    c04=load_module("c04105",C04_SCRIPT)
    streams=c04.rederive_digit_streams()
    controls=c04.run_controls(c04.load_oracle(),c04.build_blobs(streams[1]),c04.build_materials(streams[0]))
    if not controls.get("all_pass",False): raise AssertionError("C04 positive/negative controls failed")
    candidates, source=matrix_scalars()
    blob=base.base64.b64decode(base.BLOB_B64,validate=True)
    salt,ciphertext=blob[8:16],blob[16:]
    attempts=valid=structured=0
    seen=set(); hits=[]; padding=[]
    for label,scalar in candidates:
        # Each scalar is tested as an OpenSSL password and as a direct 32-byte key.
        for digest in ("md5","sha256"):
            key,iv=base.evp_bytes_to_key(scalar,salt,digest)
            attempts+=1; plain=base.decrypt(ciphertext,key,iv)
            if plain is not None:
                valid+=1
                if plain not in seen:
                    seen.add(plain); padding.append({"source":label,"form":"evp-"+digest,
                        "length":len(plain),"sha256":sha(plain)})
                for kind,keybytes in base.scalar_candidates(plain):
                    structured+=1; match=base.gate(keybytes)
                    if match: hits.append({"source":label,"form":"evp-"+digest,"kind":kind,**match})
        for form,key in (("raw32-zero-iv",scalar),("sha256-zero-iv",hashlib.sha256(scalar).digest())):
            attempts+=1; plain=base.decrypt(ciphertext,key,bytes(16))
            if plain is not None:
                valid+=1
                if plain not in seen:
                    seen.add(plain); padding.append({"source":label,"form":form,
                        "length":len(plain),"sha256":sha(plain)})
                for kind,keybytes in base.scalar_candidates(plain):
                    structured+=1; match=base.gate(keybytes)
                    if match: hits.append({"source":label,"form":form,"kind":kind,**match})
    report={
      "schema":"phase32-matrix-aes-materials-v1",
      "experiment":"105-phase32-aes-matrix-materials-2026-12-31",
      "source_experiment":"103-seven-by-sixteen-matrix-2026-12-31",
      "chain4_plaintext_sha256":source["plaintext_sha256"],
      "matrix_scalar_count":len(candidates),
      "attempts":attempts,"valid_padding_events":valid,"unique_plaintexts":len(seen),
      "structured_scalar_candidates":structured,
      "status":"EXACT_TARGET_MATCH" if hits else ("PADDING_ONLY" if valid else "NO_MATCH"),
      "positive_control":"C04 all_pass",
      "positive_control_result":controls,
      "matches":hits,"padding_diagnostics":padding,
      "scope":"Exact 549 Experiment-103 scalar outputs tested as EVP-MD5/SHA256 password bytes and direct raw32/SHA256 zero-IV AES-256-CBC materials."
    }
    OUT.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in ("positive_control_result","padding_diagnostics")},indent=2))
if __name__=="__main__": main()
