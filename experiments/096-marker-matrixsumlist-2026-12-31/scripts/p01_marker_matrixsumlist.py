"""P01 — creator-order marker matrixsumlist hypothesis on canonical 14x14 grid.

The 161-token image is now proven to be a transport-encoded message, not a
numeric matrix. This probe returns to the original 14x14 grid, the only
primary-reproduced matrix (Phase-1 URL witness). It assigns the first 24
primes in the established marker spiral order and uses Y=4 / B=6, the
already recorded 069 arithmetic. Other cells are zero. It outputs row and
column sums; it does not convert them to text or index the Architect.
"""
from __future__ import annotations
import hashlib
import json
import math
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
IMAGE=ROOT/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png"
OUT=EXP/"results"/"p01_marker_matrixsumlist_report.json"

BLACK=(0,0,0)
WHITE=(255,255,255)
BLUE=(63,72,204)
YELLOW=(255,242,0)
OFF_WHITE=(254,254,254)
EXPECTED_MARKERS="BBBBYBBBYYBBBBYBBYYBYYBY"

def first_primes(n):
    out=[];v=2
    while len(out)<n:
        if all(v%d for d in range(2,math.isqrt(v)+1)):
            out.append(v)
        v+=1
    return out

def spiral_positions(size):
    order=[]
    top=left=0
    bottom=right=size-1
    while top<=bottom and left<=right:
        for row in range(top,bottom+1):order.append((row,left))
        left+=1
        for col in range(left,right+1):order.append((bottom,col))
        bottom-=1
        if left<=right:
            for row in range(bottom,top-1,-1):order.append((row,right))
            right-=1
        if top<=bottom:
            for col in range(right,left-1,-1):order.append((top,col))
            top+=1
    return order

def center_grid(path):
    im=Image.open(path).convert("RGB")
    width=min(im.width,im.height if im.height>=1048 else im.width)
    if im.width==350:
        cell=25
        grid=[[im.getpixel((col*cell+cell//2,row*cell+cell//2)) for col in range(14)] for row in range(14)]
    else:
        grid=[[im.getpixel((int((col+0.5)*width/14),int((row+0.5)*width/14))) for col in range(14)] for row in range(14)]
    return im,grid

def axis_sums(m):
    return {
      "row_sums":[sum(row) for row in m],
      "column_sums":[sum(m[r][c] for r in range(14)) for c in range(14)],
      "total":sum(map(sum,m)),
    }

def main():
    im,grid=center_grid(IMAGE)
    order=spiral_positions(14)
    colours=[grid[r][c] for r,c in order]
    marker_positions=[(r,c,col) for (r,c),col in zip(order,colours) if col in (BLUE,YELLOW)]
    marker_letters="".join("B" if col==BLUE else "Y" for _,_,col in marker_positions)
    if len(marker_positions)!=24 or marker_letters!=EXPECTED_MARKERS:
        raise AssertionError(f"canonical marker control failed: {len(marker_positions)} {marker_letters}")
    allowed={BLACK,WHITE,BLUE,YELLOW,OFF_WHITE}
    unexpected=sorted({pix for row in grid for pix in row if pix not in allowed})
    if unexpected:
        raise AssertionError(f"unexpected sampled cell colours: {unexpected}")
    primes=first_primes(24)
    blue=[[0]*14 for _ in range(14)]
    yellow=[[0]*14 for _ in range(14)]
    combined=[[0]*14 for _ in range(14)]
    mapping=[]
    for i,((r,c,col),p) in enumerate(zip(marker_positions,primes),1):
        # The authenticated 069 arithmetic sums prime values by marker colour;
        # colour resistor values 4/6 are recorded separately, not multiplied.
        value=p
        if col==BLUE:blue[r][c]=value
        else:yellow[r][c]=value
        combined[r][c]=value
        mapping.append({"marker_index_1based":i,"row_1based":r+1,"column_1based":c+1,
                        "colour":"blue" if col==BLUE else "yellow","prime":p,
                        "resistor_value":6 if col==BLUE else 4,"matrix_value":value})
    b=axis_sums(blue);y=axis_sums(yellow);c=axis_sums(combined)
    blue_prime_sum=sum(p for p,x in zip(primes,marker_positions) if x[2]==BLUE)
    yellow_prime_sum=sum(p for p,x in zip(primes,marker_positions) if x[2]==YELLOW)
    if blue_prime_sum!=484 or yellow_prime_sum!=479:
        raise AssertionError(f"069 color-prime totals drifted: {blue_prime_sum}/{yellow_prime_sum}")
    if c["total"]!=blue_prime_sum+yellow_prime_sum:
        raise AssertionError("combined matrix total does not conserve color prime sums")
    # Explicit zeroing alternatives from 069: single blue prime 5, or blue 2+3.
    zeroing=[]
    for label,indices in (("single-blue-prime5",[3]),("two-blue-primes2-and3",[1,2])):
        zblue=[row[:] for row in blue]
        zyellow=[row[:] for row in yellow]
        zcombined=[row[:] for row in combined]
        for idx in indices:
            item=mapping[idx-1]
            rr=item["row_1based"]-1;cc=item["column_1based"]-1
            zblue[rr][cc]=0;zcombined[rr][cc]=0
        zb=axis_sums(zblue);zy=axis_sums(zyellow);zc=axis_sums(zcombined)
        active=24-len(indices)
        balanced=(sum(zb["row_sums"])==sum(zy["row_sums"]))
        zeroing.append({"label":label,"zeroed_marker_indices":indices,
                        "active_markers":active,"blue_prime_total":zb["total"],
                        "yellow_prime_total":zy["total"],"balanced":balanced,
                        "blue_matrix":zb,"yellow_matrix":zy,"combined_matrix":zc})
        if not balanced or zb["total"]!=479 or zy["total"]!=479:
            raise AssertionError(f"zeroing balance control failed for {label}")
    symbolic_grid="".join("B" if px==BLUE else "Y" if px==YELLOW else "K" if px==BLACK else "W" for row in grid for px in row)
    report={
      "experiment":"096-marker-matrixsumlist-2026-12-31",
      "status":"BOUNDED_PRIMARY_OBJECT_HYPOTHESIS",
      "source_path":"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png",
      "source_sha256":hashlib.sha256(IMAGE.read_bytes()).hexdigest(),
      "image_dimensions":list(im.size),
      "grid_sampling":"same 14x14 center-grid sampling rule as the 069 audit",
      "grid_symbol_sha256":hashlib.sha256(symbolic_grid.encode("ascii")).hexdigest(),
      "marker_count":len(marker_positions),
      "marker_sequence":marker_letters,
      "marker_counts":{"blue":marker_letters.count("B"),"yellow":marker_letters.count("Y")},
      "prime_sequence":primes,
      "blue_prime_sum":blue_prime_sum,
      "yellow_prime_sum":yellow_prime_sum,
      "blue_prime_matrix":b,
      "yellow_prime_matrix":y,
      "combined_prime_matrix":c,
      "zeroing_alternatives":zeroing,
      "marker_assignments":mapping,
      "controls":{"marker_sequence_matches_069":True,"blue_sum_484":True,
                  "yellow_sum_479":True,"matrix_total_963":c["total"]==963,
                  "zeroing_alternatives_balance_479":all(z["balanced"] for z in zeroing),
                  "grid_is_14x14":len(grid)==14 and all(len(row)==14 for row in grid)},
      "interpretation_limit":"This is the natural matrixsumlist hypothesis: 14x14 canonical grid, first 24 primes assigned in the established marker spiral, prime values placed at marker cells, other cells zero; B=6/Y=4 are recorded as separate resistor values. Both explicit zeroing alternatives from 069 are included. It does not prove this is the author's intended operation, and no sums are converted to indices, text, passwords, or key material."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"P01 marker-matrixsumlist: markers={len(marker_positions)} blue={marker_letters.count('B')} yellow={marker_letters.count('Y')} sums={blue_prime_sum}/{yellow_prime_sum} total={c['total']} controls=True")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
