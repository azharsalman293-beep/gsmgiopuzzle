#!/usr/bin/env python3
"""Complementary prime-slot zeroing test for the canonical 14x14 poster."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
A=ROOT/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png"
B=ROOT/"raw/github/puzzlehunt-gsmgio-5btc-puzzle/working/puzzle.png"
EXPECTED_SHA="38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830"
TARGETS=[
 "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe",
 "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa",
]
P=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G=(0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
   0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
COLORS={"black":(0,0,0),"white":(255,255,255),"blue":(63,72,204),
        "yellow":(255,242,0),"offwhite":(254,254,254)}

def sha(b): return hashlib.sha256(b).digest()
def b58check(payload):
    raw=payload+hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    alphabet="123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    n=int.from_bytes(raw,"big"); out=""
    while n:
        n,r=divmod(n,58); out=alphabet[r]+out
    return "1"*(len(raw)-len(raw.lstrip(b"\0")))+(out or "1")
def point_add(a,b):
    if a is None:return b
    if b is None:return a
    x1,y1=a;x2,y2=b
    if x1==x2 and (y1+y2)%P==0:return None
    if a==b: m=(3*x1*x1)*pow(2*y1,-1,P)%P
    else:m=(y2-y1)*pow((x2-x1)%P,-1,P)%P
    x3=(m*m-x1-x2)%P; y3=(m*(x1-x3)-y1)%P
    return x3,y3
def pubkey(k,compressed):
    q=None; add=G
    while k:
        if k&1:q=point_add(q,add)
        add=point_add(add,add); k>>=1
    if q is None: raise ValueError("point at infinity")
    x,y=q
    return (bytes([2+(y&1)])+x.to_bytes(32,"big")) if compressed else b"\x04"+x.to_bytes(32,"big")+y.to_bytes(32,"big")
def address(k,compressed):
    h=hashlib.new("ripemd160",sha(pubkey(k,compressed))).digest()
    return b58check(b"\x00"+h)
def prime_set(limit):
    return {n for n in range(2,limit+1) if all(n%d for d in range(2,int(n**0.5)+1))}
def spiral(n):
    out=[]; top=left=0; bottom=right=n-1
    while top<=bottom and left<=right:
        for row in range(top,bottom+1):out.append((row,left))
        left+=1
        for col in range(left,right+1):out.append((bottom,col))
        bottom-=1
        if left<=right:
            for row in range(bottom,top-1,-1):out.append((row,right))
            right-=1
        if top<=bottom:
            for col in range(right,left-1,-1):out.append((top,col))
            top+=1
    return out
def derive_grid():
    raw=A.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=EXPECTED_SHA:raise SystemExit("canonical poster hash mismatch")
    if hashlib.sha256(B.read_bytes()).digest()!=hashlib.sha256(raw).digest():raise SystemExit("two preserved poster copies differ")
    with Image.open(A) as im:
        im=im.convert("RGB"); w,h=im.size
        width=min(w,h if h>=1048 else w)
        grid=[[im.getpixel((int((c+0.5)*width/14),int((r+0.5)*width/14))) for c in range(14)] for r in range(14)]
    allowed=set(COLORS.values())
    unknown=sorted({p for row in grid for p in row if p not in allowed})
    if unknown:raise SystemExit("unexpected sampled grid colours: "+repr(unknown))
    if len(grid)!=14 or any(len(row)!=14 for row in grid):raise SystemExit("grid shape failure")
    return grid,im.size
def scalar_forms(candidate):
    d=sha(candidate); dh=d.hex().encode("ascii")
    dd=sha(d)
    return {"sha256":d,"double_sha256":dd,"sha256_of_sha256_digest":sha(d),
      "sha256_of_lower_hex":sha(dh),"sha256_of_upper_hex":sha(d.hex().upper().encode("ascii")),
      "sha256_of_double_sha256":sha(dd)}
def main():
    grid,size=derive_grid(); order=spiral(14)
    color_digit={COLORS["black"]:"0",COLORS["white"]:"9",COLORS["blue"]:"6",COLORS["yellow"]:"4"}
    candidates=[]
    for offwhite in ("zero","white9"):
      for limit in (91,192,196):
        primes=prime_set(limit)
        if offwhite=="zero": color_digit[COLORS["offwhite"]]="0"
        else: color_digit[COLORS["offwhite"]]="9"
        original="".join(color_digit[grid[r][c]] for r,c in order)
        for mode in ("replace-with-ascii-zero","omit-prime-positions"):
          if mode=="replace-with-ascii-zero":
            out="".join("0" if i+1 in primes else ch for i,ch in enumerate(original))
          else:
            out="".join(ch for i,ch in enumerate(original) if i+1 not in primes)
          candidates.append({"label":f"offwhite={offwhite}; prime_limit={limit}; mode={mode}",
            "prime_count":len(primes),"length":len(out),"stream":out,
            "sha256":hashlib.sha256(out.encode("ascii")).hexdigest()})
    unique={}
    for c in candidates:unique.setdefault(c["stream"],[]).append(c["label"])
    tested={}
    for stream,labels in unique.items():
      for form,raw in scalar_forms(stream.encode("ascii")).items():
        scalar=int.from_bytes(raw,"big")
        if not 1<=scalar<N:continue
        addrs={"compressed":address(scalar,True),"uncompressed":address(scalar,False)}
        tested[raw.hex()]={"labels":labels,"derivation":form,"scalar_hex":raw.hex(),
          "addresses":addrs,"matches":[t for t in TARGETS if t in addrs.values()]}
    # Positive controls: scalar 1 must reproduce standard generator addresses.
    controls={"scalar_1_compressed":address(1,True),
      "scalar_1_uncompressed":address(1,False)}
    if controls["scalar_1_compressed"]!="1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH":raise SystemExit("compressed positive control failed")
    if controls["scalar_1_uncompressed"]!="1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm":raise SystemExit("uncompressed positive control failed")
    matches=[v for v in tested.values() if v["matches"]]
    result={"experiment":"145","status":"MATCH" if matches else "NO_EXACT_TARGET_MATCH",
      "source":{"path":str(A.relative_to(ROOT)),"sha256":EXPECTED_SHA,"dimensions":list(size),
        "duplicate_source_path":str(B.relative_to(ROOT)),"duplicate_sha256_verified":True},
      "construction":"canonical 14x14 down-first counter-clockwise spiral; resistor digits B=6,Y=4,black=0,white=9; prime-index complement zeroing",
      "variants":candidates,"unique_streams":len(unique),"unique_scalar_derivations":len(tested),
      "positive_controls":controls,"targets":TARGETS,"matches":matches,
      "scope_note":"Only the previously untested complementary family that zeroes prime-numbered spiral positions was tested. This is not an AES-password test and does not close other interpretations of the creator hint."}
    out=ROOT/"experiments/145-prime-slot-complement-zeroing/results.json"
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:result[k] for k in ("experiment","status","unique_streams","unique_scalar_derivations","matches","positive_controls")},indent=2))
if __name__=="__main__":main()
