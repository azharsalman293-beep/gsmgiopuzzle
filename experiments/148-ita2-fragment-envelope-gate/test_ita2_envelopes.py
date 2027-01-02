#!/usr/bin/env python3
"""Test the exact Experiment 147 fragment against the registered AES envelope set."""
from __future__ import annotations
import base64, hashlib, importlib.util, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
C04_PATH=ROOT/"experiments/075-digitstream-blobs-2026-11-29/scripts/c04_digitstream_decrypt.py"
ITA2_PATH=ROOT/"experiments/147-rabbit-prime-deletion-ita2/test_ita2.py"
FINAL_AES_B64=("U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46zgKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4")
TARGETS=["1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe","17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa"]

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None: raise RuntimeError("cannot load "+str(path))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

def candidate_materials():
    m=load("experiment147_ita2",ITA2_PATH)
    rabbit=m.extract(); p=m.primes(182)
    hits=[]
    for orientation,mat in m.symmetries(rabbit).items():
      for complement in (False,True):
        source=(1-mat if complement else mat).flatten().tolist()
        bits0="".join(str(int(v)) for v in source)
        bits="".join(b for i,b in enumerate(bits0,1) if i not in p)
        for little in (False,True):
          visible,tokens,codes=m.decode(bits,little)
          if visible=="NOTE E ETNAHC AO":
            hits.append((orientation,complement,little,bits,bytes(codes),visible,tokens))
    if len(hits)!=1: raise SystemExit(f"expected one exact ITA2 fragment, found {len(hits)}")
    orientation,complement,little,bits,codes,visible,tokens=hits[0]
    packed=int(bits,2).to_bytes(18,"big")
    bases={
      "visible_text":visible.encode("ascii"),
      "visible_text_no_spaces":visible.replace(" ","").encode("ascii"),
      "raw_ita2_code_bytes":codes,
      "prime_deleted_140bit_packed":packed,
    }
    materials={}
    for name,data in bases.items():
      expansions={
        "raw":data,
        "sha256_digest":hashlib.sha256(data).digest(),
        "sha256_hex_ascii":hashlib.sha256(data).hexdigest().encode("ascii"),
        "double_sha256_digest":hashlib.sha256(hashlib.sha256(data).digest()).digest(),
      }
      for form,value in expansions.items():
        label=f"{name}/{form}"
        materials.setdefault(value,[]).append(label)
    rows=[{"label":" | ".join(labels),"_password":data,"is_32byte_raw":len(data)==32}
          for data,labels in materials.items()]
    provenance={"orientation":orientation,"complement":complement,
      "bit_order":"little" if little else "big","visible_text":visible,
      "tokens":tokens,"raw_code_bytes_sha256":hashlib.sha256(codes).hexdigest(),
      "packed_bits_sha256":hashlib.sha256(packed).hexdigest(),
      "material_forms":len(rows)}
    return rows,provenance

def main():
    c04=load("c04_candidate_probe",C04_PATH)
    streams,regions=c04.rederive_digit_streams()
    blobs=c04.build_blobs(regions)
    base_materials=c04.build_materials(streams)
    oracle=c04.load_oracle()
    controls=c04.run_controls(oracle,blobs,base_materials)
    if not controls.get("all_pass",False): raise SystemExit("C04 positive/negative controls failed")
    # Add the distinct 96-byte Phase-3.2 notebook AES blob B8, pinned in Experiment 104.
    b8=base64.b64decode(FINAL_AES_B64,validate=True)
    if b8[:8]!=b"Salted__" or len(b8[16:])%16: raise SystemExit("B8 identity/alignment control failed")
    blobs.append({"blob_id":"B8_phase32_final","description":"Phase 3.2 notebook final Salted__ AES blob",
      "source":"Experiment 104 pinned FINAL_AES_B64","size":len(b8),
      "sha256":hashlib.sha256(b8).hexdigest(),"salted_header":True,
      "salt_hex":b8[8:16].hex(),"ciphertext_size":len(b8)-16,
      "ciphertext_block_aligned":True,"_data":b8,"_ct":b8[16:],"_salt":b8[8:16]})
    materials,provenance=candidate_materials()
    attempts=skipped=padding_hits=structured_hits=letter_hits=0
    positives=[];target_matches=[]
    for blob in blobs:
      for material in materials:
        for form in c04.FORMS:
          status,raw,reason=c04.attempt_decrypt(blob,material,form)
          if status=="skipped": skipped+=1;continue
          attempts+=1
          body=c04.strict_unpad(raw) if raw is not None else None
          if body is None: continue
          padding_hits+=1
          gate=c04.plaintext_gate(body)
          if gate.get("structured_071"):structured_hits+=1
          if gate.get("a04_letter_gate_pass"):letter_hits+=1
          matches=[]
          scalar_valid=False
          if len(body)==32 and oracle.is_valid_scalar(body):
            scalar_valid=True
            addresses=oracle.addresses_from_material(body)
            matches=[v for v in addresses.values() if v in TARGETS]
            if matches: target_matches.append({"blob":blob["blob_id"],"material":material["label"],"form":form,"matches":matches})
          positives.append({"blob":blob["blob_id"],"material":material["label"],"form":form,
            "plaintext_length":len(body),"plaintext_sha256":hashlib.sha256(body).hexdigest(),
            "printable_ratio":gate.get("printable_ratio"),
            "structured_071":bool(gate.get("structured_071")),
            "a04_letter_gate_pass":bool(gate.get("a04_letter_gate_pass")),
            "gate_pass":bool(gate.get("gate_pass")),"valid_scalar":scalar_valid,
            "target_matches":matches})
    # Direct 32-byte candidate materials are independently checked against both exact target strings.
    direct_scalar_checks=[]
    for material in materials:
      b=material["_password"]
      if len(b)==32 and oracle.is_valid_scalar(b):
        addresses=oracle.addresses_from_material(b)
        hits=[v for v in addresses.values() if v in TARGETS]
        direct_scalar_checks.append({"material":material["label"],"matches":hits})
        if hits:target_matches.append({"material":material["label"],"direct_scalar_matches":hits})
    result={"experiment":"148","status":"TARGET_MATCH" if target_matches else ("LEGIBLE_AES_OPEN" if structured_hits or letter_hits else "NO_LEGIBLE_OPEN"),
      "candidate_source":"Experiment 147 unique ITA2 fragment only",
      "candidate_provenance":provenance,
      "blobs":[{"id":b["blob_id"],"size":b["size"],"sha256":b["sha256"],"salted":b["salted_header"]} for b in blobs],
      "material_count":len(materials),"attempted":attempts,"skipped":skipped,
      "padding_valid_hits":padding_hits,"structured_071_hits":structured_hits,
      "a04_letter_gate_hits":letter_hits,"direct_scalar_checks":direct_scalar_checks,
      "target_matches":target_matches,"positive_controls":controls,
      "padding_valid_outputs":positives,
      "scope":"Only four direct serializations of the single Experiment 147 fragment and four established material expansions were tested against the seven C04 blobs plus pinned B8, using the four existing AES forms. No phrase expansion, reversal, word rearrangement, or new KDF was introduced."}
    out=ROOT/"experiments/148-ita2-fragment-envelope-gate/results.json"
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:result[k] for k in ("experiment","status","material_count","attempted","skipped","padding_valid_hits","structured_071_hits","a04_letter_gate_hits","target_matches")},indent=2))
if __name__=="__main__":main()
