#!/usr/bin/env python3
"""Prime-deleted rabbit bitmap -> 5-bit ITA2/Baudot, with permutation null."""
from __future__ import annotations
import hashlib, json, random
from pathlib import Path
import numpy as np
from PIL import Image
from collections import Counter

ROOT=Path(__file__).resolve().parents[2]
IMAGE=ROOT/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png"
EXPECTED="38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830"
LETTERS={0:"",1:"E",2:"",3:"A",4:" ",5:"S",6:"I",7:"U",8:"",9:"D",10:"R",11:"J",12:"N",13:"F",14:"C",15:"K",16:"T",17:"Z",18:"L",19:"W",20:"H",21:"Y",22:"P",23:"Q",24:"O",25:"B",26:"G",28:"M",29:"X",30:"V"}
FIGURES={0:"",1:"3",2:"",3:"-",4:" ",5:"'",6:"8",7:"7",8:"",9:"$",10:"4",11:"'",12:",",13:"!",14:":",15:"(",16:"5",17:'"',18:"9",19:"2",20:"#",21:"6",22:"0",23:"1",24:"?",25:"&",26:"+",28:".",29:"/",30:";"}

def majority(block):
    return Counter(map(tuple,block.reshape(-1,3))).most_common(1)[0][0]
def primes(n):
    return {i for i in range(2,n+1) if all(i%d for d in range(2,int(i**0.5)+1))}
def symmetries(a):
    out={}
    for k in range(4):
        b=np.rot90(a,k)
        out[f"rot{k*90}"]=b
        out[f"rot{k*90}_mirror"]=np.fliplr(b)
    return out
def decode(bits,little):
    mode="letters"; visible=""; tokens=[]; codes=[]
    for i in range(0,len(bits),5):
        chunk=bits[i:i+5]
        if len(chunk)!=5: raise ValueError("bit length not divisible by 5")
        v=sum(int(x)<<j for j,x in enumerate(chunk)) if little else int(chunk,2)
        codes.append(v)
        if v==27: mode="figures";tokens.append("FIGS");continue
        if v==31: mode="letters";tokens.append("LTRS");continue
        if v==0: tokens.append("NUL");continue
        if v==2: tokens.append("LF");continue
        if v==8: tokens.append("CR");continue
        ch=(LETTERS if mode=="letters" else FIGURES).get(v,"?")
        tokens.append(ch or f"CTRL{v}")
        visible+=ch
    return visible,tokens,codes
def extract():
    raw=IMAGE.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED: raise SystemExit("poster SHA-256 mismatch")
    im=np.array(Image.open(IMAGE).convert("RGB"))
    if im.shape[:2]!=(1556,1048): raise SystemExit(f"unexpected poster dimensions {im.shape}")
    macro=[[majority(im[r*75:min((r+1)*75,1048),c*75:min((c+1)*75,1048)])
      for c in range(14)] for r in range(14)]
    micro=np.empty((70,70),dtype=object)
    for r in range(70):
      for c in range(70):
        micro[r,c]=majority(im[r*15:min((r+1)*15,1048),c*15:min((c+1)*15,1048)])
    mask=np.zeros((70,70),dtype=np.uint8); residual=[]
    for r in range(70):
      for c in range(70):
        if micro[r,c]!=macro[r//5][c//5]:
          mask[r,c]=1;residual.append((r,c,micro[r,c]))
    if len(residual)!=37 or any(tuple(col)!=(0,0,0) for _,_,col in residual):
      raise SystemExit("rabbit overlay extraction control failed")
    r0=min(r for r,_,_ in residual);r1=max(r for r,_,_ in residual)
    c0=min(c for _,c,_ in residual);c1=max(c for _,c,_ in residual)
    rabbit=mask[r0:r1+1,c0:c1+1]
    if rabbit.shape!=(13,14) or int(rabbit.sum())!=37: raise SystemExit("rabbit bbox mismatch")
    return rabbit

def main():
    rabbit=extract()
    rawbits="".join(str(int(v)) for v in rabbit.flatten())
    p=primes(182)
    if len(p)!=42: raise SystemExit("prime-count control failed")
    filtered="".join(b for i,b in enumerate(rawbits,1) if i not in p)
    if len(filtered)!=140 or len(filtered)%5: raise SystemExit("prime deletion did not yield 28 five-bit groups")
    variants=[]
    for orientation,mat in symmetries(rabbit).items():
      for complement in (False,True):
        source=(1-mat if complement else mat).flatten().tolist()
        bits0="".join(str(int(v)) for v in source)
        bits="".join(b for i,b in enumerate(bits0,1) if i not in p)
        for little in (False,True):
          visible,tokens,codes=decode(bits,little)
          variants.append({"orientation":orientation,"complement":complement,
            "bit_order":"little" if little else "big","codes":codes,
            "tokens":tokens,"visible_text":visible,"contains_NOTE":"NOTE" in visible})
    note_hits=[v for v in variants if v["contains_NOTE"]]
    # Deterministic permutation null: 10,000 random 13x14 bitmaps with exactly 37 ones.
    rng=random.Random(1472027);note_any=0;exact_any=0
    for _ in range(10000):
      sample=np.zeros((13,14),dtype=np.uint8)
      for ix in rng.sample(range(182),37): sample.flat[ix]=1
      found_note=False;found_exact=False
      for mat in symmetries(sample).values():
        for complement in (False,True):
          source=(1-mat if complement else mat).flatten().tolist()
          s="".join(str(int(v)) for v in source)
          s="".join(b for i,b in enumerate(s,1) if i not in p)
          for little in (False,True):
            visible,_,_=decode(s,little)
            if "NOTE" in visible:found_note=True
            if visible=="NOTE E ETNAHC AO":found_exact=True
      note_any+=found_note;exact_any+=found_exact
    # Positive control for the standard letters-mode ITA2 table.
    inverse={v:k for k,v in LETTERS.items() if v}
    sample_text="GSMG NOTE"
    sample_bits="".join(format(inverse[ch],"05b") for ch in sample_text)
    control=decode(sample_bits,False)[0]
    if control!=sample_text: raise SystemExit("ITA2 positive control failed")
    result={"experiment":"147","status":"CANDIDATE_FRAGMENT_ONLY" if note_hits else "NO_NOTE_FRAGMENT",
      "source":{"path":str(IMAGE.relative_to(ROOT)),"sha256":EXPECTED},
      "extraction":{"rabbit_bbox":[13,14],"bits_before_filter":182,"prime_positions_deleted":42,
        "bits_after_filter":140,"five_bit_codes":28,"ones_before_filter":int(rabbit.sum()),
        "ones_after_filter":sum(int(b) for b in filtered)},
      "candidate_hits":note_hits,
      "variants_tested":len(variants),
      "permutation_null":{"samples":10000,"seed":1472027,
        "random_masks_with_any_NOTE":note_any,
        "random_masks_with_exact_candidate_text":exact_any,
        "note_hit_rate":round(note_any/10000,6)},
      "positive_control":{"input":sample_text,"decoded":control,"passed":True},
      "interpretation":"One anti-transpose, non-complement, MSB-first ITA2 reading yields 'NOTE E ETNAHC AO' after prime-indexed deletion and removal of NUL/CR/LF controls. 'ETNAHC' is the reverse spelling of 'CHANTE'. This is a candidate fragment, not a coherent plaintext or key. The 10,000-mask null model shows that NOTE alone is uncommon but not impossible; the exact full text was not reproduced by the null sample. Further interpretation requires independent creator evidence, not arbitrary reordering."}
    out=ROOT/"experiments/147-rabbit-prime-deletion-ita2/results.json"
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"experiment":147,"status":result["status"],"variants":len(variants),
      "note_hits":len(note_hits),"candidate_text":note_hits[0]["visible_text"] if note_hits else None,
      "null_note_hits":note_any,"null_exact_hits":exact_any,"positive_control":True},indent=2))
if __name__=="__main__":main()
