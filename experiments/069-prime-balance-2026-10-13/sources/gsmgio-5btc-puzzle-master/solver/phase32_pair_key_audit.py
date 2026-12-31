"""Test whether Phase 3.2 AES plaintext carries two 32-byte prize keys."""
from __future__ import annotations
import hashlib, importlib.util, json, sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=Path(__file__).resolve().parents[5]
BASE_PATH=HERE/"phase32_final_aes_rebuild.py"
MATRIX_PATH=HERE/"phase32_matrix_aes_materials.py"
OUT=HERE/"phase32_pair_key_audit.json"

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); sys.modules[name]=mod
    spec.loader.exec_module(mod); return mod

def main():
    base=load("base_pair_audit",BASE_PATH)
    matrix=load("matrix_pair_audit",MATRIX_PATH)
    matrix_candidates,source=matrix.matrix_scalars()
    materials=base.candidate_materials()
    # Preserve distinct material byte strings while recording provenance labels.
    merged={}
    for label,value in materials.items(): merged.setdefault(value,[]).append("phrase:"+label)
    for label,value in matrix_candidates: merged.setdefault(value,[]).append("matrix:"+label)
    blob=base.base64.b64decode(base.BLOB_B64,validate=True)
    salt,ct=blob[8:16],blob[16:]
    attempts=padding=window_checks=0
    singles=[]; pairs=[]; pad_records=[]; seen=set()

    def inspect(plain, labels, form):
        nonlocal window_checks
        windows=[]
        for off in range(len(plain)-31):
            chunk=plain[off:off+32]
            window_checks+=1
            hit=base.gate(chunk)
            if hit:
                windows.append((off,hit["prize"],hashlib.sha256(chunk).hexdigest()))
                singles.append({"sources":labels,"form":form,"offset":off,
                                "prize":hit["prize"],"key_sha256":hashlib.sha256(chunk).hexdigest()})
        for i,a in enumerate(windows):
            for b in windows[i+1:]:
                if a[1]!=b[1] and abs(a[0]-b[0])>=32:
                    pairs.append({"sources":labels,"form":form,
                                  "first_offset":a[0],"first_prize":a[1],"first_key_sha256":a[2],
                                  "second_offset":b[0],"second_prize":b[1],"second_key_sha256":b[2]})

    for material,labels in merged.items():
        forms=[]
        for digest in ("sha256","md5"):
            key,iv=base.evp_bytes_to_key(material,salt,digest)
            forms.append(("evp-"+digest,key,iv))
        forms.append(("sha256-zero-iv",hashlib.sha256(material).digest(),bytes(16)))
        if len(material)==32: forms.append(("raw32-zero-iv",material,bytes(16)))
        for form,key,iv in forms:
            attempts+=1
            plain=base.decrypt(ct,key,iv)
            if plain is None: continue
            padding+=1
            digest=hashlib.sha256(plain).hexdigest()
            if digest not in seen:
                seen.add(digest)
                pad_records.append({"sources":labels,"form":form,"length":len(plain),"sha256":digest})
            inspect(plain,labels,form)

    result={
      "schema":"phase32-two-key-audit-v1",
      "candidate_material_bytes":len(merged),
      "source_matrix_scalars":len(matrix_candidates),
      "attempts":attempts,"valid_padding_events":padding,
      "unique_plaintexts":len(seen),"32_byte_windows_checked":window_checks,
      "single_target_key_windows":singles,
      "two_distinct_prize_key_pairs":pairs,
      "status":"TWO_KEY_TARGET_MATCH" if pairs else ("SINGLE_KEY_WINDOW_MATCH" if singles else ("PADDING_ONLY" if padding else "NO_MATCH")),
      "padding_diagnostics":pad_records,
      "interpretation":"Tests every 32-byte window and disjoint pair of windows in each validly unpadded plaintext against both prize HASH160 targets. No private key bytes are stored."
    }
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="padding_diagnostics"},indent=2))
if __name__=="__main__": main()
