"""P01 — reproduce the documented Chain-4 plaintext from repository bytes.

The 1169-byte Cosmic slice is trimmed, XORed by the documented 8-byte
mask, and decrypted as an OpenSSL Salted__ AES-256-CBC blob using the
documented 32-byte raw password composition. The script never writes
plaintext, candidate-x blocks, password bytes, or the 30-byte operand.
It also independently reconstructs the 35-byte selector from the Bifid
odd stream using 1-indexed prime positions 2,3,5,7.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
COSMIC=ROOT/"experiments/004-cosmic/cosmic_decrypted.bin"
J04=ROOT/"experiments/081-order-as-carrier-2026-12-06/scripts/j04_permutation_key_material.py"
OUT=EXP/"results"/"p01_chain4_reconstruction_report.json"

EC=bytes.fromhex("38d4f4c90cb45fdfc8cff50d0ed1c5")
ES=bytes.fromhex("740a25de4b8e946d0a5ae2667a23a2")
MASK=bytes.fromhex("b657264f2f6e6921")
EXPECTED_SALT=bytes.fromhex("5bbd88ac32481bca")
EXPECTED_PLAINTEXT_SHA="e4269ed5fbb202a81e5e1aa6b5190fdd1ea126b2c8547ea7cdbdf45387ea135b"
EXPECTED_OPERAND="2dca9ebcdc7722e80ab9aa8bb166ab2cc79c2fef75ce3c638f45b3e70537"
EXPECTED_77=[0,2,3,8,9,12,26]
BIFID_MAP={"D":"00","B":"01","C":"10","E":"11"}
FIELD_P=int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F",16)

def sha(b):return hashlib.sha256(b).hexdigest()

def evp_bytes_to_key(password,salt):
    out=b"";block=b""
    while len(out)<48:
        block=hashlib.md5(block+password+salt).digest()
        out+=block
    return out[:32],out[32:48]

def load_j04():
    spec=importlib.util.spec_from_file_location("j04_chain4",J04)
    if spec is None or spec.loader is None:raise RuntimeError("cannot load J04 source")
    m=importlib.util.module_from_spec(spec);sys.modules["j04_chain4"]=m;spec.loader.exec_module(m)
    return m

def build_selector(engine):
    page=engine.PRIMARY_PAGE.read_bytes()
    textarea=re.findall(rb"<textarea[^>]*>(.*?)</textarea>",page,re.S)[0]
    compact=b"".join(textarea.split()).decode("ascii")
    lead,tail=compact[:91].upper(),compact[195:765].upper()
    key="".join(dict.fromkeys(lead))
    decoded=engine.decode(tail,engine.square(key))
    if len(decoded)!=570 or not decoded.startswith("BTCSEED"):
        raise AssertionError("Bifid TAIL570 reproduction failed")
    odd=decoded[0::2]
    if len(odd)!=285 or set(odd)-set(BIFID_MAP):
        raise AssertionError("odd stream alphabet/length mismatch")
    out=[]
    for group_index in range(35):
        group=odd[group_index*8:(group_index+1)*8]
        bits="".join(BIFID_MAP[group[i]] for i in (1,2,4,6))
        out.append(int(bits,2))
    leftover=odd[280:]
    if leftover!="DDDCE":
        raise AssertionError(f"odd-stream leftover drifted: {leftover}")
    if len(out)!=35:
        raise AssertionError("selector byte count mismatch")
    return bytes(out),{"lead_sha256":sha(lead.encode("ascii")),
                       "tail_sha256":sha(tail.encode("ascii")),
                       "decoded_sha256":sha(decoded.encode("ascii")),
                       "odd_stream_sha256":sha(odd.encode("ascii")),
                       "odd_length":len(odd),"leftover":leftover}

def main():
    if len(EC)!=15 or len(ES)!=15 or len(MASK)!=8:
        raise AssertionError("key component or mask length mismatch")
    cosmic=COSMIC.read_bytes()
    if len(cosmic)!=1327:
        raise AssertionError(f"Cosmic length {len(cosmic)} != 1327")
    eb2=cosmic[64:66]
    if eb2.hex()!="59cc":
        raise AssertionError(f"E_B[:2] drifted: {eb2.hex()}")
    mystery=cosmic[158:1327]
    if len(mystery)!=1169:
        raise AssertionError("mystery slice length mismatch")
    trimmed=mystery[:-1]
    if len(trimmed)!=1168:
        raise AssertionError("drop-last ciphertext length mismatch")
    blob=bytes(v^MASK[i%len(MASK)] for i,v in enumerate(trimmed))
    if blob[:8]!=b"Salted__" or blob[8:16]!=EXPECTED_SALT:
        raise AssertionError("XOR layer did not reproduce Salted__ header/salt")
    ciphertext=blob[16:]
    if len(ciphertext)!=1152 or len(ciphertext)%16:
        raise AssertionError("Chain4 AES ciphertext is not 1152 aligned bytes")
    password=EC+ES+eb2
    if len(password)!=32:
        raise AssertionError("raw32 password composition length mismatch")
    key,iv=evp_bytes_to_key(password,blob[8:16])
    dec=Cipher(algorithms.AES(key),modes.CBC(iv)).decryptor()
    padded=dec.update(ciphertext)+dec.finalize()
    pad=padded[-1]
    if not 1<=pad<=16 or padded[-pad:]!=bytes([pad])*pad:
        raise AssertionError("Chain4 PKCS7 padding invalid")
    plaintext=padded[:-pad]
    if len(plaintext)!=1151 or sha(plaintext)!=EXPECTED_PLAINTEXT_SHA:
        raise AssertionError(f"Chain4 plaintext mismatch: len={len(plaintext)} sha={sha(plaintext)}")
    if plaintext[0:1]!=b"+":
        raise AssertionError("Chain4 instruction marker is not '+'")
    operand=plaintext[1:31]
    if operand.hex()!=EXPECTED_OPERAND:
        raise AssertionError("30-byte operand mismatch")
    blocks=[plaintext[31+i*32:31+(i+1)*32] for i in range(35)]
    if len(blocks)!=35 or any(len(b)!=32 for b in blocks):
        raise AssertionError("35x32 candidate-x block layout mismatch")
    x_values=[int.from_bytes(b,"big") for b in blocks]
    def valid_curve_x(x):
        if x>=FIELD_P:return False
        rhs=(pow(x,3,FIELD_P)+7)%FIELD_P
        return rhs==0 or pow(rhs,(FIELD_P-1)//2,FIELD_P)==1
    valid_x=[valid_curve_x(x) for x in x_values]
    if sum(valid_x)!=22:
        raise AssertionError(f"valid secp256k1 x-coordinate count {sum(valid_x)} != 22")
    markers=[i for i,b in enumerate(blocks) if b"\x77" in b]
    if markers!=EXPECTED_77:
        raise AssertionError(f"0x77 marker blocks mismatch: {markers}")
    selector,selector_meta=build_selector(load_j04())
    residues=[v%5 for v in selector]
    if len(selector)!=35:
        raise AssertionError("selector/Chain4 block count mismatch")
    report={
      "experiment":"097-chain4-reconstruction-2026-12-31",
      "status":"REPRODUCTION_PASS",
      "sources":{
        "cosmic_length":len(cosmic),"cosmic_sha256":sha(cosmic),
        "mystery_slice":"[158:1327]","mystery_length":len(mystery),
        "trimmed_length":len(trimmed),"xor_mask_sha256":sha(MASK),
        "salt":blob[8:16].hex(),"ciphertext_length":len(ciphertext),
        "E_C_length":len(EC),"E_S_length":len(ES),"E_B_prefix":eb2.hex(),
        "raw32_password_sha256":sha(password)
      },
      "chain4":{
        "plaintext_length":len(plaintext),"plaintext_sha256":sha(plaintext),
        "instruction_marker":"+", "operand_length":len(operand),
        "operand_sha256":sha(operand),"candidate_x_blocks":len(blocks),
        "block_bytes":32,"valid_secp256k1_x_coordinates":sum(valid_x),
        "invalid_x_coordinates":len(blocks)-sum(valid_x),
        "0x77_block_indices":markers
      },
      "selector":{
        "length":len(selector),"sha256":sha(selector),
        "hex":selector.hex(),"residues_mod5":residues,
        "residue_counts":{str(i):residues.count(i) for i in range(5)},
        "source":selector_meta
      },
      "controls":{"slice_and_drop_last":True,"xor_salted_header":True,
                  "salt_pin":True,"evp_md5_aes256cbc":True,
                  "pkcs7_unpad":True,"plaintext_hash":True,
                  "operand_pin":True,"35_candidate_x_blocks":True,
                  "valid_x_coordinate_count_22":True,"0x77_positions":True,
                  "selector_35_bytes":True},
      "interpretation_limit":"Reproduces the documented Chain4 plaintext and selector only. The XOR mask has secondary provenance; this is not proof of author intent. No point-operation schedule or target key is tested. Plaintext, password and candidate-x blocks are not written."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 chain4-reconstruction: plaintext=1151/{sha(plaintext)[:12]} blocks=35 valid_x={sum(valid_x)}/35 selector=35/{sha(selector)[:12]} controls=True")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
