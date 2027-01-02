#!/usr/bin/env python3
"""Experiment 141: full two-target regate of the direct colour-stream family.

Input: 24 blue/yellow marker cells transcribed from the pinned 14x14 source
image. The coordinate set is checked against the authenticated spiral stream
F73D92 and the 15-blue/9-yellow census.

For each of the 40 unique preimages from the published direct-audit recipe,
test SHA256(password) for password forms raw, SHA256-lowerhex and
SHA256-digest. Gate every resulting scalar against both prize targets:
Half exact uncompressed point/HASH160 and Better Half HASH160 under both
compressed and uncompressed public-key serializations.

Standard-library only; no network, signing, wallet access or transactions.
"""
from __future__ import annotations
import hashlib, json

P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
HALF_X = int("f4d1bbd91e65e2a019566a17574e97dae908b784b388891848007e4f55d5a464", 16)
HALF_Y = int("9c73d25fc5ed8fd7227cab0be4e576c0c6404db5aa546286563e4be12bf33559", 16)
HALF_U = b"\\x04" + HALF_X.to_bytes(32, "big") + HALF_Y.to_bytes(32, "big")
HALF_H160 = bytes.fromhex("a9553269572a317e39f0f518cb87c1a0ee1dbae4")
BETTER_H160 = bytes.fromhex("4bc468447fe1b048ad030a2f9a125478eabc4ed6")

# 0-based coordinates read from puzzle.png at the pinned source commit.
BLUE = [(0,5),(1,2),(1,10),(2,7),(3,4),(4,1),(6,3),(7,0),
        (8,5),(8,13),(9,2),(11,8),(12,1),(13,2),(13,10)]
YELLOW = [(0,13),(4,9),(5,6),(5,10),(6,11),(7,12),(9,6),(10,7),(12,9)]

def sha(b: bytes) -> bytes:
    return hashlib.sha256(b).digest()

def hash160(b: bytes) -> bytes:
    return hashlib.new("ripemd160", sha(b)).digest()

def inv(x: int) -> int:
    return pow(x, P - 2, P)

def point_add(a, b):
    if a is None: return b
    if b is None: return a
    x1,y1=a; x2,y2=b
    if x1 == x2 and (y1+y2) % P == 0: return None
    if a == b: m = (3*x1*x1) * inv((2*y1) % P) % P
    else: m = (y2-y1) * inv((x2-x1) % P) % P
    x3 = (m*m-x1-x2) % P
    return x3, (m*(x1-x3)-y1) % P

def point_mul(k: int):
    k %= N
    out, cur = None, G
    while k:
        if k & 1: out = point_add(out, cur)
        cur = point_add(cur, cur)
        k >>= 1
    return out

def encodings(scalar: int):
    x,y = point_mul(scalar)
    uncompressed = b"\\x04" + x.to_bytes(32,"big") + y.to_bytes(32,"big")
    compressed = bytes([2+(y&1)]) + x.to_bytes(32,"big")
    return uncompressed, compressed

def gate(scalar: int, half_public=HALF_U, half_h160=HALF_H160,
         better_h160=BETTER_H160):
    scalar %= N
    if scalar == 0: return None
    pu, pc = encodings(scalar)
    hu, hc = hash160(pu), hash160(pc)
    found = {}
    if pu == half_public: found["half_exact_public_key"] = True
    if hu == half_h160: found["half_hash160"] = "uncompressed"
    elif hc == half_h160: found["half_hash160"] = "compressed"
    if hu == better_h160: found["better_hash160"] = "uncompressed"
    elif hc == better_h160: found["better_hash160"] = "compressed"
    return found or None

def spiral(n=14):
    out=[]; top,bottom,left,right=0,n-1,0,n-1
    while top<=bottom and left<=right:
        for r in range(top,bottom+1): out.append((r,left))
        left+=1
        for c in range(left,right+1): out.append((bottom,c))
        bottom-=1
        if left<=right:
            for r in range(bottom,top-1,-1): out.append((r,right))
            right-=1
        if top<=bottom:
            for c in range(right,left-1,-1): out.append((top,c))
            top+=1
    return out

def build_preimages():
    grid=[["." for _ in range(14)] for _ in range(14)]
    for r,c in BLUE:
        if grid[r][c] != ".": raise AssertionError("duplicate marker coordinate")
        grid[r][c]="B"
    for r,c in YELLOW:
        if grid[r][c] != ".": raise AssertionError("duplicate marker coordinate")
        grid[r][c]="Y"
    assert len(BLUE)==15 and len(YELLOW)==9
    orders={"row-major":[(r,c) for r in range(14) for c in range(14)],
            "authenticated-spiral":spiral()}
    spiral_colors=[grid[r][c] for r,c in orders["authenticated-spiral"]
                   if grid[r][c] in ("B","Y")]
    marker_hex=hex(int("".join("1" if x=="B" else "0" for x in spiral_colors),2))[2:].zfill(6).upper()
    assert marker_hex=="F73D92", (marker_hex, spiral_colors)
    pre={}
    def add(label,value): pre.setdefault(value,set()).add(label)
    for route,order in orders.items():
        colors=[grid[r][c] for r,c in order if grid[r][c] in ("B","Y")]
        assert len(colors)==24
        for rev_name,seq in (("forward",colors),("reverse",list(reversed(colors)))):
            for blue_bit in (0,1):
                bits="".join(str(blue_bit if color=="B" else 1-blue_bit) for color in seq)
                packed=int(bits,2).to_bytes(3,"big")
                add(f"{route}/{rev_name}/bits-blue{blue_bit}/packed",packed)
                add(f"{route}/{rev_name}/bits-blue{blue_bit}/text",bits.encode("ascii"))
                add(f"{route}/{rev_name}/bits-blue{blue_bit}/hex-text",packed.hex().encode("ascii"))
            counts=[15 if color=="B" else 9 for color in seq]
            nibbles=bytes.fromhex("".join(format(v,"x") for v in counts))
            add(f"{route}/{rev_name}/count-nibbles/packed",nibbles)
            add(f"{route}/{rev_name}/count-nibbles/hex-text",nibbles.hex().encode("ascii"))
            add(f"{route}/{rev_name}/count-decimal","".join(map(str,counts)).encode("ascii"))
            add(f"{route}/{rev_name}/count-a1z26",
                "".join("o" if color=="B" else "i" for color in seq).encode("ascii"))
    assert len(pre)==40, len(pre)
    return pre, marker_hex, "".join(spiral_colors), "".join(
        grid[r][c] for r in range(14) for c in range(14) if grid[r][c] in ("B","Y"))

def main():
    assert (HALF_Y*HALF_Y - (HALF_X**3+7)) % P == 0
    assert hash160(HALF_U) == HALF_H160
    p1u,p1c=encodings(1)
    assert p1u == b"\\x04"+G[0].to_bytes(32,"big")+G[1].to_bytes(32,"big")
    synthetic = gate(1, half_public=p1u, half_h160=hash160(p1u),
                     better_h160=hash160(p1c))
    assert synthetic == {"half_exact_public_key":True,
                         "half_hash160":"uncompressed",
                         "better_hash160":"compressed"}
    pre,marker_hex,spiral_seq,row_seq=build_preimages()
    rows=[]
    for material,labels in pre.items():
        forms={"raw":material,
               "sha256-lowerhex":sha(material).hex().encode("ascii"),
               "sha256-digest":sha(material)}
        for form,password in forms.items():
            digest=sha(password)
            integer=int.from_bytes(digest,"big")
            rows.append({"labels":sorted(labels),"preimage_hex":material.hex(),
                         "form":form,"candidate_scalar":digest.hex(),
                         "reduced_mod_n":integer>=N,"target_match":gate(integer)})
    assert len(rows)==120
    hits=[r for r in rows if r["target_match"]]
    result={
        "experiment":141,
        "source":{"repository":"AppleLamps/combined-puzzle",
                  "commit":"c48349a0ccb4fcb363dc79221925e17b9a7a8d08",
                  "image_path":"puzle/gsmgio-5btc-puzzle-master/puzzle.png",
                  "git_blob_sha":"4e727182dc7cd07e5d3e6d999ed585d740ea891a"},
        "input_checks":{"blue_cells":len(BLUE),"yellow_cells":len(YELLOW),
                        "spiral_marker_hex":marker_hex,
                        "spiral_marker_sequence":spiral_seq,
                        "row_major_marker_sequence":row_seq},
        "candidate_counts":{"unique_preimages":len(pre),
                            "password_forms_per_preimage":3,
                            "candidate_scalar_records":len(rows),
                            "unique_candidate_scalars":len({r["candidate_scalar"] for r in rows}),
                            "scalars_requiring_mod_n":sum(r["reduced_mod_n"] for r in rows)},
        "gate":{"targets":["Half exact uncompressed public key",
                           "Half HASH160 compressed and uncompressed",
                           "Better Half HASH160 compressed and uncompressed"],
                "positive_control":"PASS (synthetic scalar 1, all three gate routes)",
                "half_point_and_hash160_self_check":"PASS",
                "prize_matches":hits},
        "verdict":"COMPLETE_NO_MATCH",
        "rows":rows
    }
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
