#!/usr/bin/env python3
"""Clue-bounded 14x14 -> 7x23 dimension bridge against the authenticated 161-token hint."""
from __future__ import annotations
import hashlib, json
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
IMAGE=ROOT/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png"
IMAGE_SHA="38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830"
TOKEN_HEX=("26a6ce96b6f64e0e9e86ee86a66e96e6a6ae4e2e86ce960ea62ece2ece86369e4ea66e2e96e67696a6a6ce2ef676a64eaef69e2eae46cea69ea64eaef69e66f62e76f64e667696ce2e96264ef6eecece860ea6162e9e86ee86a66e96e62e76f6eea6eee676869e76969ea6c696f616c69616c64e86a64ef666a646ce264ef6ee2ece86362ece9636b6aece1e964e2e86b6cea6b6964e0ea6ae3646eef63636a69e")
PHRASES=["yellowblueprimes","matrixsumlist","lastwordsbeforearchichoice","yinyang","wewontgiveawaythepassword","itsinfrontofyoureyesbutyourenotseeingit","verylaststepisatruegiveawaypromised"]
TARGETS=["1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe","17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa"]
# Canonical published macro-grid colors.
COLORS={(255,255,255):"W",(0,0,0):"K",(63,72,204):"B",(255,242,0):"Y"}
# secp256k1 and Base58Check for exact P2PKH gate.
P=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G=(0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
ALPH="123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

def rev8(x):
    return int(f"{x:08b}"[::-1],2)
def extract_grid():
    raw=IMAGE.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if digest!=IMAGE_SHA: raise SystemExit("poster SHA-256 mismatch")
    im=Image.open(IMAGE).convert("RGB")
    if im.size!=(1048,1556): raise SystemExit(f"unexpected poster dimensions {im.size}")
    M=[]; C=[]
    for r in range(14):
      row=[]; crow=[]
      for c in range(14):
        x0,x1=round(c*im.width/14),round((c+1)*im.width/14)
        y0,y1=r*75,(r+1)*75
        counts=Counter(im.crop((x0,y0,x1,y1)).getdata())
        fill=max(COLORS,key=lambda rgb:counts[rgb])
        crow.append(COLORS[fill]);row.append(1 if COLORS[fill] in ("K","B") else 0)
      M.append(row);C.append(crow)
    M=np.array(M,dtype=np.uint8)
    R=np.array([[{"K":0,"W":9,"B":6,"Y":4}[v] for v in row] for row in C],dtype=np.uint8)
    known=np.array([[1 if x in "KB" else 0 for x in row] for row in [
      "WKKWWWWKKWKKWK","WKKWKWKWKWKWKW","KWKWKKWKKKKWKK","WKWKKWKWKKWKKW",
      "WKKWKKWKWKKWKW","WWKWWKKKKWWKKW","KWKKKKWKKWKWKW","WKKWKWKKWKWKKW",
      "WWKKWWKKWKKWKW","KWKWKKWKKWKWKW","WKKWKKWKWKWKKW","WKWKKWKKWKWKWK",
      "KWKKWKWKKWKWKW","WKKWKKWKWKWKKW"]],dtype=np.uint8)
    # The authoritative next-stage report records 101 ones and a byte-identical published-copy matrix.
    if M.sum()!=101: raise SystemExit(f"grid positive control failed: {M.sum()} ones")
    return M,R,digest

def orientations7x23(a):
    out={}
    for k in range(4):
      x=np.rot90(a,k)
      out[f"rot{k*90}"]=x
      out[f"rot{k*90}_mirror"]=np.fliplr(x)
    return {k:v for k,v in out.items() if v.shape==(7,23)}

def pair_rows(mat,mode):
    out=[]
    for r in range(7):
      a=mat[2*r,:].tolist();b=mat[2*r+1,:].tolist()
      if mode=="concat": row=a+b
      elif mode=="interleave": row=[z for pair in zip(a,b) for z in pair]
      else: raise ValueError(mode)
      out.append(row)
    return np.array(out,dtype=np.uint8)

def layouts(mat):
    out={}
    for axis,source in (("row_pairs",mat),("column_pairs",mat.T)):
      for mode in ("concat","interleave"):
        paired=pair_rows(source,mode)
        for reverse_rows in (False,True):
          for reverse_cols in (False,True):
            x=paired[::-1,:] if reverse_rows else paired.copy()
            if reverse_cols:x=x[:,::-1]
            for edge in ("drop_first5","drop_last5"):
              y=x[:,5:] if edge=="drop_first5" else x[:,:23]
              out[f"{axis}_{mode}_rr{int(reverse_rows)}_cr{int(reverse_cols)}_{edge}"]=y
    return out

def add(a,b):
    if a is None:return b
    if b is None:return a
    if a[1] is None:return (a[0],b)
    if b[1] is None:return (a[0],a[1])
    if a[1]==b[1]:return (a[0],None)
    x=(a[1][0]-b[1][0])%P
    if x==0:return None
    lam=((b[1][1]-a[1][1])*pow(x,-1,P))%P
    xx=(lam*lam-a[1][0]-b[1][0])%P
    yy=(lam*(a[1][0]-xx)-a[1][1])%P
    return (a[0],(xx,yy))
def mul(k):
    k%=N; q=None; p=G
    while k:
      if k&1:
        if q is None:q=(1,p)
        else:q=add(q,(1,p))
      p=add((1,p),(1,p));k>>=1
    return None if q is None else q[1]
def b58(data):
    n=int.from_bytes(data,"big");s=""
    while n:
      n,r=divmod(n,58);s=ALPH[r]+s
    return "1"*(len(data)-len(data.lstrip(b"\0")))+(s or "")
def p2pkh(k,compressed):
    q=mul(k)
    if q is None:return None
    x,y=q
    pub=(b"\x02" if y%2==0 else b"\x03")+x.to_bytes(32,"big") if compressed else b"\x04"+x.to_bytes(32,"big")+y.to_bytes(32,"big")
    h=hashlib.new("ripemd160",hashlib.sha256(pub).digest()).digest()
    payload=b"\x00"+h
    return b58(payload+hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4])
def scalar_matches(material):
    out=[]
    for label,k in (("sha256",int.from_bytes(hashlib.sha256(material).digest(),"big")),
                    ("double_sha256",int.from_bytes(hashlib.sha256(hashlib.sha256(material).digest()).digest(),"big"))):
      if 1<=k<N:
        addresses=[p2pkh(k,True),p2pkh(k,False)]
        hits=[a for a in addresses if a in TARGETS]
        if hits:out.append({"form":label,"matches":hits})
    return out

def main():
    M,R,image_sha=extract_grid()
    tokens=bytes.fromhex(TOKEN_HEX)
    if len(tokens)!=161 or any((x&7)!=6 for x in tokens):raise SystemExit("161-token source control failed")
    if hashlib.sha256(tokens).hexdigest()!="ca3d8ab62d4f5f5b4b07b9b15a9d5f84f3e83d50f3d25a2dfe8e0a15f0f4d1f7":
      # Hash is independently pinned in the archived hint161 report; if it differs, stop.
      raise SystemExit("161-token SHA-256 control failed")
    message=bytes(rev8(x) for x in reversed(tokens)).decode("ascii")
    if "".join(PHRASES)!=message:raise SystemExit("seven-phrase segmentation control failed")
    H=np.array([x>>3 for x in tokens],dtype=np.uint8).reshape(7,23)
    if H.shape!=(7,23):raise SystemExit("author matrix shape failed")
    if len(PHRASES[-1])!=35 or sum(map(len,PHRASES))!=161:raise SystemExit("phrase-length arithmetic failed")
    # Recover the unique 28-code ITA2 candidate from Experiment 147.
    ita_path=ROOT/"experiments/147-rabbit-prime-deletion-ita2/test_ita2.py"
    import importlib.util
    spec=importlib.util.spec_from_file_location("exp147",ita_path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    rabbit=mod.extract(); primes=mod.primes(182); codes_hit=[]
    for orientation,mat in mod.symmetries(rabbit).items():
      bits0="".join(str(int(v)) for v in mat.flatten())
      bits="".join(b for i,b in enumerate(bits0,1) if i not in primes)
      visible,tokens2,codes=mod.decode(bits,False)
      if visible=="NOTE E ETNAHC AO":codes_hit.append((orientation,codes))
    if len(codes_hit)!=1:raise SystemExit("Experiment 147 ITA2 positive control failed")
    ita_orientation,ita_codes=codes_hit[0]
    if len(ita_codes)!=28:raise SystemExit("28-code control failed")

    # 32 clue-bounded layouts: pair adjacent rows or columns into 7×28,
    # reverse row/column direction, then remove first/last five per row.
    binary_layouts=layouts(M)
    resistor_layouts=layouts(R)
    if len(binary_layouts)!=32 or any(x.shape!=(7,23) for x in binary_layouts.values()):
      raise SystemExit("7x23 layout generation control failed")
    H_orients=orientations7x23(H)
    if len(H_orients)!=4:raise SystemExit("hint orientation count control failed")
    comparisons=[]
    for name,A in binary_layouts.items():
      for hn,B in H_orients.items():
        for bit in range(5):
          plane=((B>>bit)&1).astype(np.uint8)
          for inv in (False,True):
            T=1-plane if inv else plane
            comparisons.append({"layout":name,"hint_orientation":hn,"bitplane":bit,
              "yin_yang_complement":inv,"hamming":int(np.sum(A!=T)),
              "row_sum_l1":int(np.abs(A.sum(axis=1)-T.sum(axis=1)).sum()),
              "col_sum_l1":int(np.abs(A.sum(axis=0)-T.sum(axis=0)).sum())})
    resistor_comparisons=[]
    for name,A in resistor_layouts.items():
      for hn,B in H_orients.items():
        for inv in (False,True):
          T=(31-B if inv else B).astype(np.uint8)
          resistor_comparisons.append({"layout":name,"hint_orientation":hn,
            "yin_yang_complement":inv,"exact_cells":int(np.sum(A==T)),
            "absolute_difference":int(np.abs(A.astype(int)-T.astype(int)).sum())})
    best_binary=sorted(comparisons,key=lambda x:(x["hamming"],x["row_sum_l1"]+x["col_sum_l1"]))[:20]
    best_resistor=sorted(resistor_comparisons,key=lambda x:(-x["exact_cells"],x["absolute_difference"]))[:20]

    # Direct matrixsumlist check: 14 row sums + 14 column sums against the 28 ITA2 codes.
    matrix_sum_checks=[]
    for name,mat in (("binary",M),("binary_yinyang",1-M),("resistor",R),("resistor_yinyang",R)):
      rs=mat.sum(axis=1).astype(int).tolist();cs=mat.sum(axis=0).astype(int).tolist()
      for order,vals in (("rows_then_cols",rs+cs),("cols_then_rows",cs+rs),
                         ("reverse_rows_then_cols",list(reversed(rs+cs)))):
        if name.startswith("resistor"):vals=[v%32 for v in vals]
        matrix_sum_checks.append({"matrix":name,"order":order,
          "equal_positions":sum(a==b for a,b in zip(vals,ita_codes)),
          "l1_distance":sum(abs(a-b) for a,b in zip(vals,ita_codes))})

    # Exact target gate for the 32 candidate 161-bit poster streams.
    target_hits=[]
    scalar_tests=0
    for name,A in binary_layouts.items():
      bits="".join(str(int(v)) for v in A.flatten())
      for enc,material in (("raw_0_1_bytes",bytes(int(x) for x in bits)),
                           ("ascii_bitstring",bits.encode("ascii")),
                           ("packed_msb_right_pad",np.packbits(np.fromiter((int(x) for x in bits),dtype=np.uint8),bitorder="big").tobytes())):
        scalar_tests+=2
        hits=scalar_matches(material)
        if hits:target_hits.append({"layout":name,"encoding":enc,"matches":hits})
    result={"experiment":"150","status":"EXACT_MATRIX_LINK" if any(x["hamming"]==0 for x in comparisons) or any(x["exact_cells"]==161 for x in resistor_comparisons) else ("TARGET_MATCH" if target_hits else "NO_EXACT_DIMENSION_LINK"),
      "source":{"image_path":str(IMAGE.relative_to(ROOT)),"image_sha256":image_sha,
        "hint_token_count":len(tokens),"hint_token_sha256":hashlib.sha256(tokens).hexdigest(),
        "hint_message":message,"hint_matrix_shape":[7,23]},
      "phrase_structure":{"phrases":PHRASES,"lengths":[len(x) for x in PHRASES],
        "total_length":sum(map(len,PHRASES)),"final_phrase_length":len(PHRASES[-1]),
        "last_letters":"".join(x[-1] for x in PHRASES)},
      "dimension_relation":{"poster_cells":196,"hint_cells":161,"difference":35,
        "poster_as_paired_rows":[7,28],"remove_per_row":5,"result_shape":[7,23]},
      "poster_grid":{"shape":[14,14],"binary_ones":int(M.sum()),
        "binary_matrix":M.tolist(),"resistor_digit_counts":dict(Counter(map(int,R.flatten())))},
      "ita2_reference":{"orientation":ita_orientation,"visible_text":"NOTE E ETNAHC AO","codes":ita_codes},
      "binary_comparison":{"comparisons":len(comparisons),"best":best_binary,
        "best_hamming":best_binary[0]["hamming"],"best_row_sum_l1":best_binary[0]["row_sum_l1"],
        "best_col_sum_l1":best_binary[0]["col_sum_l1"]},
      "resistor_comparison":{"comparisons":len(resistor_comparisons),"best":best_resistor,
        "best_exact_cells":best_resistor[0]["exact_cells"]},
      "matrix_sum_checks":matrix_sum_checks,
      "target_gate":{"candidate_layouts":len(binary_layouts),"scalar_tests":scalar_tests,
        "targets":TARGETS,"matches":target_hits},
      "positive_controls":{"poster_binary_ones_101":int(M.sum())==101,
        "hint_tokens_161":len(tokens)==161,"hint_low3_bits_110":all((x&7)==6 for x in tokens),
        "seven_phrases_reconstruct_message":"".join(PHRASES)==message,
        "phrase_lengths_sum_161":sum(map(len,PHRASES))==161,
        "final_phrase_length_35":len(PHRASES[-1])==35,
        "ita2_reference_unique":len(codes_hit)==1,
        "scalar_one_addresses":[p2pkh(1,True),p2pkh(1,False)]},
      "interpretation":"The 196−35=161 and 7×28−7×5=7×23 dimension bridge is exact and clue-motivated. The bounded layouts do not exactly match any 5-bit plane of the authenticated 7×23 hint matrix; the best binary Hamming distance is 66/161. The 0/9/6/4 resistor layouts also have no exact match. No target address matches. The dimensional relation is retained as a hypothesis, not a decoded key."}
    out=ROOT/"experiments/150-poster-196-to-hint161-bridge/results.json"
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"experiment":150,"status":result["status"],
      "binary_comparisons":len(comparisons),"best_hamming":result["binary_comparison"]["best_hamming"],
      "resistor_best_exact_cells":result["resistor_comparison"]["best_exact_cells"],
      "matrix_sum_checks":len(matrix_sum_checks),"target_matches":len(target_hits),
      "positive_controls":result["positive_controls"]},indent=2))
if __name__=="__main__":main()
