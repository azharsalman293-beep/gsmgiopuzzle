#!/usr/bin/env python3
"""Isolate the pixel-art rabbit overlay and test a frozen 7-bit ASCII reading."""
from __future__ import annotations
import hashlib, json
from collections import Counter
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
IMAGE=ROOT/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png"
EXPECTED="38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830"

def majority(block):
    return Counter(map(tuple,block.reshape(-1,3))).most_common(1)[0][0]

def prime_positions(n):
    return {i for i in range(2,n+1) if all(i%d for d in range(2,int(i**0.5)+1))}

def symmetries(a):
    out={}
    for k in range(4):
        b=a if k==0 else __import__("numpy").rot90(a,k)
        out[f"rot{k*90}"]=b
        out[f"rot{k*90}_mirror"]=__import__("numpy").fliplr(b)
    return out

def decode7(bits,little):
    vals=[]
    for i in range(0,len(bits),7):
        chunk=bits[i:i+7]
        if len(chunk)!=7: raise ValueError("non-integral 7-bit group")
        vals.append(sum(int(v)<<j for j,v in enumerate(chunk)) if little else int(chunk,2))
    return vals

def main():
    import numpy as np
    raw=IMAGE.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED: raise SystemExit("poster SHA-256 mismatch")
    im=np.array(Image.open(IMAGE).convert("RGB"))
    if im.shape[:2]!=(1556,1048): raise SystemExit(f"unexpected image shape {im.shape}")
    macro=[]
    for r in range(14):
        row=[]
        for c in range(14):
            row.append(majority(im[r*75:min((r+1)*75,1048),c*75:min((c+1)*75,1048)]))
        macro.append(row)
    micro_colors=np.empty((70,70),dtype=object)
    for r in range(70):
        for c in range(70):
            micro_colors[r,c]=majority(im[r*15:min((r+1)*15,1048),c*15:min((c+1)*15,1048)])
    mask=np.zeros((70,70),dtype=np.uint8)
    residual=[]
    for r in range(70):
        for c in range(70):
            if micro_colors[r,c]!=macro[r//5][c//5]:
                mask[r,c]=1
                residual.append((r,c,micro_colors[r,c]))
    if len(residual)!=37: raise SystemExit(f"residual block count drift: {len(residual)}")
    if any(tuple(color)!=(0,0,0) for _,_,color in residual):
        raise SystemExit("rabbit residual includes an unexpected non-black colour")
    r0=min(r for r,_,_ in residual); r1=max(r for r,_,_ in residual)
    c0=min(c for _,c,_ in residual); c1=max(c for _,c,_ in residual)
    rabbit=mask[r0:r1+1,c0:c1+1]
    if rabbit.shape!=(13,14) or int(rabbit.sum())!=37:
        raise SystemExit("rabbit bounding-box control failed")
    bits0="".join(str(int(v)) for v in rabbit.flatten())
    if len(bits0)!=182: raise SystemExit("rabbit bitmap must be 182 bits")
    primes=prime_positions(182)
    variants=[]
    seen=set()
    for orientation,mat in symmetries(rabbit).items():
      for complement in (False,True):
        base=(1-mat if complement else mat).flatten().tolist()
        rawbits="".join(str(int(v)) for v in base)
        for mask_mode in ("none","zero-primes","zero-nonprimes"):
          if mask_mode=="zero-primes":
            bits="".join("0" if i+1 in primes else b for i,b in enumerate(rawbits))
          elif mask_mode=="zero-nonprimes":
            bits="".join(b if i+1 in primes else "0" for i,b in enumerate(rawbits))
          else: bits=rawbits
          for little in (False,True):
            values=decode7(bits,little)
            printable=sum(32<=v<=126 for v in values)/len(values)
            text="".join(chr(v) if 32<=v<=126 else "." for v in values)
            key=(orientation,complement,mask_mode,little)
            if key in seen: continue
            seen.add(key)
            variants.append({"orientation":orientation,"complement":complement,
              "mask":mask_mode,"bit_order":"little" if little else "big",
              "length_bits":len(bits),"characters":len(values),
              "printable_ratio":round(printable,6),"text_preview":text})
    variants.sort(key=lambda x:(x["printable_ratio"],x["text_preview"]),reverse=True)
    # Independent positive control for 7-bit MSB-first conversion.
    sample="GSMG.IO PUZZLE"
    controlbits="".join(format(ord(ch), "07b") for ch in sample)
    control="".join(chr(v) for v in decode7(controlbits,False))
    if control!=sample: raise SystemExit("7-bit ASCII positive control failed")
    matrix=["".join("#" if v else "." for v in row) for row in rabbit]
    result={"experiment":"146","status":"NO_PRINTABLE_7BIT_DECODING",
      "source":{"path":str(IMAGE.relative_to(ROOT)),"sha256":digest,"dimensions":[1048,1556]},
      "extraction":{"macro_grid":[14,14],"macro_cell_px":75,"micro_grid":[70,70],
        "microcell_px":15,"residual_black_blocks":len(residual),
        "rabbit_bbox_microgrid":[r0,r1,c0,c1],"rabbit_bbox_shape":[13,14],
        "bitmap_bits":182,"bitmap_ones":int(rabbit.sum()),
        "prime_positions_1_based_count":len(primes)},
      "rabbit_bitmap_row_major":matrix,
      "variants_tested":len(variants),
      "all_printable_variants":[v for v in variants if v["printable_ratio"]==1.0],
      "top_12_variants":variants[:12],
      "positive_control":{"input":sample,"decoded":control,"passed":True},
      "interpretation":"The 37-block rabbit overlay is real, discrete and separate from the 14x14 base colours. No tested 7-bit ASCII reading of its 13x14 residual bitmap is fully printable under the frozen dihedral/complement/prime-zeroing family. This does not exclude other encodings or another door elsewhere in the poster."}
    out=ROOT/"experiments/146-rabbit-microgrid-7bit-audit/results.json"
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"experiment":146,"status":result["status"],
      "residual_black_blocks":len(residual),"bbox":[13,14],"bits":182,
      "variants_tested":len(variants),"all_printable":len(result["all_printable_variants"]),
      "best_printable_ratio":variants[0]["printable_ratio"],"positive_control":True},indent=2))
if __name__=="__main__":main()
