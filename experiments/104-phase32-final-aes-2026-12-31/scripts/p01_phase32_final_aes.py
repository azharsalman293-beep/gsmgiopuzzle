"""P01 — test the previously omitted Phase-3.2 final OpenSSL AES blob.

The final Salted__ AES string in phase3.2.ipynb is B8. It is not among the
seven blobs in C04. Test only clue-derived materials already present in the
repo: canonical seven passwords, LEAD91/TAIL570-derived streams, stated
Beaufort key THE MATRIX HAS YOU, matrixsumlist readings, Architect/Yin-Yang
word readings, and the 7x16 password/survivor candidate scalars.
"""
from __future__ import annotations
import base64
import hashlib
import importlib.util
import json
import string
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
C04_SCRIPT=ROOT/"experiments/075-digitstream-blobs-2026-11-29/scripts/c04_digitstream_decrypt.py"
YY_SCRIPT=ROOT/"experiments/098-yinyang-operation-maps-2026-12-31/scripts/p01_yinyang_operation_maps.py"
SAL_BIFID_SCRIPT=ROOT/"experiments/sal_final_search/sal_bifid.py"
M099_SCRIPT=ROOT/"experiments/099-matrixsumlist-passwords-2026-12-31/scripts/p01_matrixsumlist_passwords.py"
M100_SCRIPT=ROOT/"experiments/100-14x14-matrixsumlist-2026-12-31/scripts/p01_14x14_matrixsumlist.py"
W101_SCRIPT=ROOT/"experiments/101-architect-yinyang-words-2026-12-31/scripts/p01_architect_yinyang_words.py"
W102_SCRIPT=ROOT/"experiments/102-14x14-architect-yinyang-2026-12-31/scripts/p01_14x14_architect_yinyang.py"
OUT=EXP/"results"/"p01_phase32_final_aes_report.json"
N=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TOKENS=["matrixsumlist","enter","lastwordsbeforearchichoice","thispassword",
        "matrixsumlist","yourlastcommand","secondanswer"]
BEAUFORT_KEY="THEMATRIXHASYOU"
FINAL_AES_B64="U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46zgKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4"
FORMS=("F1_evp_sha256_salted","F2_evp_md5_salted","F3_sha256key_cbc_zero_iv","F4_rawkey_cbc_zero_iv")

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

def add_material(merged,label,data):
    if isinstance(data,str):data=data.encode("ascii")
    data=bytes(data)
    if not data:return
    merged.setdefault(data,[]).append(label)

def import_materials(merged,materials,prefix):
    for i,m in enumerate(materials):
        labels=m.get("labels") or [m.get("label") or f"material_{i:04d}"]
        add_material(merged,prefix+":"+ "|".join(labels),m["_password"])

def lucas_indices(n):
    return [i for i in range(n) if (i&(n-1))==i]

def reduce_cells(values,mode):
    if mode=="xor":return int.from_bytes(bxor([v.to_bytes(32,"big") for v in values]),"big")%N
    if mode=="sum":return sum(values)%N
    raise ValueError(mode)

def matrix_103_candidates(values,marker_indices,operand):
    blocks=[v.to_bytes(32,"big") for v in values]
    unmarked_indices=[i for i in range(35) if i not in set(marker_indices)]
    unmarked=[blocks[i] for i in unmarked_indices]
    survivor_positions=lucas_indices(28)
    survivors=[unmarked[i] for i in survivor_positions]
    if len(survivors)!=16:raise AssertionError("expected 16 XOR-triangle survivors")
    hashes=[hashlib.sha256(t.encode()).digest() for t in TOKENS]
    raw=[]
    def emit(label,v):
        v=v%N
        if v:
            raw.append((label,v.to_bytes(32,"big")))
    for cellop in ("xor","add"):
        cells=[]
        for h in hashes:
            row=[]
            for s in survivors:
                if cellop=="xor":v=int.from_bytes(bytes(a^b for a,b in zip(h,s)),"big")%N
                else:v=(int.from_bytes(h,"big")+int.from_bytes(s,"big"))%N
                row.append(v)
            cells.append(row)
        for red in ("xor","sum"):
            rows=[reduce_cells(row,red) for row in cells]
            cols=[reduce_cells([cells[i][j] for i in range(7)],red) for j in range(16)]
            vals=[(f"{cellop}_{red}_row{i}",v) for i,v in enumerate(rows)]
            vals += [(f"{cellop}_{red}_col{j}",v) for j,v in enumerate(cols)]
            for axis,arr in (("rows",rows),("cols",cols)):
                for i in range(len(arr)//2):
                    a,b=arr[i],arr[-1-i]
                    vals.append((f"{cellop}_{red}_{axis}_yin_sum{i}",(a+b)%N))
                    vals.append((f"{cellop}_{red}_{axis}_yin_diff{i}",abs(a-b)%N))
                if len(arr)%2:vals.append((f"{cellop}_{red}_{axis}_center",arr[len(arr)//2]))
            for label,v in vals:
                emit(label+"_none",v)
                emit(label+"_plus_operand",v+operand)
                emit(label+"_minus_operand",v-operand)
    if len(raw)!=549:raise AssertionError(f"7x16 candidate count drift: {len(raw)}")
    return raw,unmarked_indices,survivor_positions,[unmarked_indices[i] for i in survivor_positions]

def beaufort(text,key,alphabet):
    if not text or not key:return None
    pos={c:i for i,c in enumerate(alphabet)}
    if any(c not in pos for c in text) or any(c not in pos for c in key):return None
    m=len(alphabet)
    return "".join(alphabet[(pos[key[i%len(key)]]-pos[ch])%m] for i,ch in enumerate(text))

def b58decode(s):
    alphabet="123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    n=0
    for ch in s:
        if ch not in alphabet:return None
        n=n*58+alphabet.index(ch)
    raw=n.to_bytes((n.bit_length()+7)//8,"big") if n else b""
    pad=len(s)-len(s.lstrip("1"))
    return b"\x00"*pad+raw

def extract_scalars(body,oracle):
    found=[]
    def check(b,label):
        if len(b)!=32:return
        r=oracle.is_valid_scalar(b)
        if r:
            q=oracle.addresses_from_material(b)
            hits=[{"serialization":k,"target":v} for k,v in q.items()
                  if v=="1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"]
            found.append({"source":label,"scalar_sha256":sha(b),"valid_scalar":True,"hits":hits})
    if len(body)==32:check(body,"raw32")
    if len(body)==64:check(body[:32],"raw64_first");check(body[32:],"raw64_second")
    # ASCII hex encodings of one or two scalars.
    try:
        s=body.decode("ascii").strip()
        if s.startswith("0x"):s=s[2:]
        if len(s) in (64,128) and all(c in string.hexdigits for c in s):
            z=bytes.fromhex(s)
            if len(z)==32:check(z,"hex32")
            elif len(z)==64:check(z[:32],"hex64_first");check(z[32:],"hex64_second")
        # WIF / Base58Check, without retaining the decoded secret.
        if 50<=len(s)<=53:
            decoded=b58decode(s)
            if decoded and len(decoded) in (37,38):
                payload,checksum=decoded[:-4],decoded[-4:]
                if hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]==checksum:
                    if payload[:1]==b"\x80" and len(payload) in (33,34):
                        check(payload[1:33],"WIF")
    except (UnicodeDecodeError,ValueError):
        pass
    return found

def main():
    c04=load_module("c04_104",C04_SCRIPT)
    streams,regions=c04.rederive_digit_streams()
    base_blobs=c04.build_blobs(regions)
    base_materials=c04.build_materials(streams)
    oracle=c04.load_oracle()
    controls=c04.run_controls(oracle,base_blobs,base_materials)
    if not controls.get("all_pass",False):raise AssertionError("C04 controls failed")

    # Positive control: canonical seven-token XOR key decrypts Cosmic Duality.
    token_hashes=[hashlib.sha256(t.encode()).digest() for t in TOKENS]
    k7=bxor(token_hashes)
    cosmic=next(b for b in base_blobs if b["blob_id"]=="B2_cosmic_salted")
    st,raw,reason=c04.attempt_decrypt(cosmic,{"_password":k7,"is_32byte_raw":True},
                                      "F2_evp_md5_salted")
    if st!="attempted" or raw is None:raise AssertionError("canonical Cosmic decrypt unavailable")
    cosmic_body=c04.strict_unpad(raw)
    expected_cosmic=(ROOT/"experiments/004-cosmic/cosmic_decrypted.bin").read_bytes()
    if cosmic_body!=expected_cosmic:raise AssertionError("canonical seven-token Cosmic positive control mismatch")

    merged={}
    import_materials(merged,base_materials,"salphaseion_stream")
    # Canonical seven password tokens and exact documented hash/XOR forms.
    for i,t in enumerate(TOKENS):
        h=token_hashes[i]
        add_material(merged,f"canonical_token_{i+1}_{t}",t)
        add_material(merged,f"canonical_token_sha256_raw_{i+1}",h)
        add_material(merged,f"canonical_token_sha256_hex_{i+1}",h.hex())
    concat="".join(TOKENS)
    add_material(merged,"canonical_tokens_concat",concat)
    add_material(merged,"canonical_tokens_space_join"," ".join(TOKENS))
    add_material(merged,"canonical_token_hashes_concat",b"".join(token_hashes))
    add_material(merged,"canonical_token_hashes_concat_hex",b"".join(token_hashes).hex())
    add_material(merged,"canonical_seven_token_xor_raw",k7)
    add_material(merged,"canonical_seven_token_xor_hex",k7.hex())
    add_material(merged,"canonical_tokens_concat_sha256",hashlib.sha256(concat.encode()).digest())
    add_material(merged,"explicit_beaufort_key_THEMATRIXHASYOU",BEAUFORT_KEY)
    add_material(merged,"explicit_beaufort_key_lower",BEAUFORT_KEY.lower())

    # The stated Beaufort key, applied sequentially to the source streams and
    # to the canonical Bifid output rails.
    sb=load_module("sal_bifid_104",SAL_BIFID_SCRIPT)
    lead,tail=sb.load_lead(),sb.load_tail()
    square=sb.build_square(sb.first_occurrence_key(lead))
    bifid=sb.bifid_decode(tail,square,len(tail))
    even="".join(ch for ch in bifid[0::2] if ch not in "IO")
    odd="".join(ch for ch in bifid[1::2] if ch not in "IO")
    beaufort_inputs={"lead91_raw":lead,"tail570_raw":tail,"bifid570":bifid,
                     "even256":even,"odd256":odd}
    alphabets={
      "A26":string.ascii_uppercase,
      "A25":"ABCDEFGHIKLMNOPQRSTUVWXYZ",
      "A23":"ABCDEFGHKLMNPQRSTUVWXYZ"
    }
    for stream_name,text in beaufort_inputs.items():
        for aname,alphabet in alphabets.items():
            key="".join(ch for ch in BEAUFORT_KEY if ch in alphabet)
            for direction,k in (("forward",key),("reverse",key[::-1])):
                out=beaufort(text,k,alphabet)
                if out is not None:
                    add_material(merged,f"beaufort_{stream_name}_{aname}_{direction}",out)

    # Restore and execute the exact helper families 096-103 from their
    # dedicated experiment branches. Their outputs are derived in-memory;
    # reports retain hashes/counts only, never passwords or private scalars.
    yy=load_module("yy_104",YY_SCRIPT)
    values,valid,residues,operand,source=yy.reconstruct()
    marker_indices=source["0x77_block_indices"]
    if marker_indices != [0,2,3,8,9,12,26]:
        raise AssertionError("Chain4 marker provenance mismatch in 104")

    # 099: 7x5 selector matrix -> row/column sums and Yin-Yang pair readings.
    m99=load_module("matrixsumlist_099",M099_SCRIPT)
    matrix_values=[residues[i] if valid[i] else 0 for i in range(35)]
    matrix=[matrix_values[i*5:(i+1)*5] for i in range(7)]
    row_sums=[sum(row) for row in matrix]
    col_sums=[sum(matrix[r][col] for r in range(7)) for col in range(5)]
    row_pairs=[row_sums[i]+row_sums[6-i] for i in range(3)]+[row_sums[3]]
    col_pairs=[col_sums[0]+col_sums[4],col_sums[1]+col_sums[3],col_sums[2]]
    m099_materials=m99.build_candidates(matrix,row_sums,col_sums,row_pairs,col_pairs)
    import_materials(merged,m099_materials,"experiment_099")

    # 100: canonical 14x14 marker matrix variants and serializations.
    m96=load_module("marker_matrix_096",ROOT/"experiments/096-marker-matrixsumlist-2026-12-31/scripts/p01_marker_matrixsumlist.py")
    m100=load_module("matrixsumlist_100",M100_SCRIPT)
    variants,image_sha=m100.matrix_variants(m96)
    m100_materials=m100.build_materials(variants)
    import_materials(merged,m100_materials,"experiment_100")

    # 101: seven Architect words selected by the 7x5 matrixsumlist.
    m101=load_module("architect_words_101",W101_SCRIPT)
    m101_materials=m101.build_materials(row_sums,col_sums)
    import_materials(merged,m101_materials,"experiment_101")

    # 102: the 14x14 blue-prime-5 balanced matrix and last-14-word readings.
    m102=load_module("architect_words_102",W102_SCRIPT)
    blue_prime5=next(v for v in variants if v["name"]=="blue_prime5")
    if blue_prime5["active_markers"]!=23 or blue_prime5["blue_total"]!=479 or blue_prime5["yellow_total"]!=479:
        raise AssertionError("14x14 balanced matrix control mismatch in 104")
    m102_materials=m102.build_materials(blue_prime5["row_sums"],blue_prime5["column_sums"],
        blue_prime5["row_pair_sums"],blue_prime5["column_pair_sums"])
    import_materials(merged,m102_materials,"experiment_102")

    # 103: reconstruct the 7x16 password-hash/survivor matrix and include
    # its 549 explicitly enumerated scalar outputs as raw32 and ASCII-hex
    # candidate materials for the final Phase-3.2 AES blob.
    matrix_candidates,unmarked_indices,survivor_positions,survivor_source_indices=matrix_103_candidates(
        values,marker_indices,operand)
    for label,data in matrix_candidates:
        add_material(merged,"experiment_103:"+label,data)
        add_material(merged,"experiment_103_hex:"+label,data.hex())

    matrix_dependency_status={
      "yinyang_098":"restored_and_reconstructed",
      "matrixsumlist_096_100":"restored_and_reconstructed",
      "architect_yinyang_101_102":"restored_and_reconstructed",
      "seven_by_sixteen_103":"restored_and_reconstructed",
      "chain4_marker_indices":marker_indices,
      "seven_by_sixteen_candidate_count":len(matrix_candidates),
      "experiment_099_material_count":len(m099_materials),
      "experiment_100_material_count":len(m100_materials),
      "experiment_101_material_count":len(m101_materials),
      "experiment_102_material_count":len(m102_materials)
    }

    # B8 is the exact final Salted__ AES string in phase3.2.ipynb.
    b8=base64.b64decode(FINAL_AES_B64,validate=True)
    if len(b8)!=96 or b8[:8]!=b"Salted__" or len(b8[16:])!=80 or len(b8[16:])%16:
        raise AssertionError("Phase3.2 final AES framing mismatch")
    blob={"blob_id":"B8_phase3_2_final_aes","_ct":b8[16:],"_salt":b8[8:16],
          "salted_header":True,"ciphertext_block_aligned":True}
    materials=[{"labels":labels,"_password":data,"is_32byte_raw":len(data)==32}
               for data,labels in merged.items()]
    attempts=[];padding=[];target_hits=[];scalar_observations=[]
    skipped=0;attempted=0
    for mat in materials:
        for form in FORMS:
            status,raw,reason=c04.attempt_decrypt(blob,mat,form)
            rec={"material_labels":mat["labels"],"material_sha256":sha(mat["_password"]),
                 "material_length":len(mat["_password"]),"form":form,"status":status}
            if status=="skipped":
                rec["skip_reason"]=reason;skipped+=1;attempts.append(rec);continue
            attempted+=1
            body=c04.strict_unpad(raw)
            rec["padding_valid"]=body is not None
            rec["raw_plaintext_length"]=len(raw)
            rec["raw_plaintext_sha256"]=sha(raw)
            if body is not None:
                gate=c04.plaintext_gate(body)
                printable=sum(1 for x in body if x in (9,10,13) or 32<=x<=126)/max(1,len(body))
                rec.update({"body_length":len(body),"body_sha256":sha(body),
                    "printable_ratio":round(printable,5),
                    "structured_071":bool(gate["structured_071"]),
                    "a04_letter_gate":bool(gate["a04_letter_gate_pass"]),
                    "contains_markers":{
                      "INCASE":b"IN CASE" in body.upper() or b"INCASE" in body.upper(),
                      "PRIVATE":b"PRIVATE" in body.upper(),
                      "HALF":b"HALF" in body.upper(),
                      "BETTER":b"BETTER" in body.upper(),
                      "FUNDS":b"FUNDS" in body.upper(),
                      "GSMG":b"GSMG" in body.upper(),
                      "BTCSEED":b"BTCSEED" in body.upper(),
                      "MATRIX":b"MATRIX" in body.upper()
                    }})
                padding.append(rec)
                for observation in extract_scalars(body,oracle):
                    scalar_observations.append({"material_labels":mat["labels"],"form":form,
                      "body_sha256":sha(body),**observation})
                    if observation["hits"]:
                        target_hits.append({"material_labels":mat["labels"],"form":form,
                          "body_sha256":sha(body),"scalar_sha256":observation["scalar_sha256"],
                          "source":observation["source"],"hits":observation["hits"]})
            attempts.append(rec)
    report={
      "experiment":"104-phase32-final-aes-2026-12-31","status":"REPRODUCTION_PASS",
      "phase32_notebook_path":"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/phase3.2.ipynb",
      "final_aes":{"sha256":sha(b8),"length":len(b8),"salt_hex":b8[8:16].hex(),
        "ciphertext_length":len(b8[16:]),"salted_header":True},
      "canonical_seven_passwords":TOKENS,
      "canonical_key_sha256":sha(k7),
      "canonical_cosmic_positive_control":{"padding_valid":cosmic_body is not None,
        "plaintext_length":len(cosmic_body),"plaintext_sha256":sha(cosmic_body),
        "matches_committed_cosmic_plaintext":cosmic_body==expected_cosmic},
      "beaufort":{"stated_key":"THEMATRIXHASYOU","source_stream_lengths":
        {k:len(v) for k,v in beaufort_inputs.items()},
        "even256_length":len(even),"odd256_length":len(odd)},
      "matrixsumlist":{"status":"restored_and_tested",
        "experiment_099_materials":len(m099_materials),
        "experiment_100_materials":len(m100_materials)},
      "architect_yinyang":{"status":"restored_and_tested",
        "experiment_101_materials":len(m101_materials),
        "experiment_102_materials":len(m102_materials)},
      "seven_by_sixteen":{"status":"restored_and_tested",
        "candidate_scalar_count":len(matrix_candidates),
        "unmarked_block_count":len(unmarked_indices),
        "survivor_positions":survivor_positions,
        "survivor_source_block_indices":survivor_source_indices},
      "dependency_status":matrix_dependency_status,
      "candidate_material_count":len(materials),
      "forms":list(FORMS),
      "counts":{"declared_combinations":len(materials)*len(FORMS),"attempted":attempted,
        "skipped":skipped,"padding_valid":len(padding),"scalar_observations":len(scalar_observations),
        "target_hits":len(target_hits)},
      "controls":{"C04_controls_all_pass":True,
        "canonical_seven_token_Cosmic_decrypt_matches_committed_plaintext":cosmic_body==expected_cosmic,
        "B8_framing_pass":True},
      "padding_valid_results":padding,"scalar_observations":scalar_observations,
      "target_hits":target_hits,
      "interpretation_limit":"Only the exact final Phase3.2 Salted__ AES blob and clue-derived materials enumerated above were tested. This does not exhaust arbitrary passwords or KDFs. Plaintexts and private keys are never emitted."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 phase32-final-aes: materials={len(materials)} attempted={attempted} skipped={skipped} padding={len(padding)} scalar_observations={len(scalar_observations)} target_hits={len(target_hits)} cosmic_control=True")
    return 0

if __name__=="__main__":raise SystemExit(main())
