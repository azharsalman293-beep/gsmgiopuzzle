#!/usr/bin/env python3
"""Native-resolution forensic inventory of the original rabbit/second-door hint images.

No OCR, resizing, candidate password generation, cipher operation, or network access.
The script records file hashes, PNG chunk metadata, exact pixel statistics, channel
LSB counts, row/column transitions, and exact-duplicate checks over the preserved
hint corpus. All paths are repository-relative and immutable inputs.
"""
from __future__ import annotations
import hashlib, json, struct, zlib
from collections import Counter
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
CORPUS = ROOT / "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints"
TARGETS = [
    "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2021-12-02-another-door-hint.png",
    "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2020-01-14-roses-are-red.png",
    "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2020-08-02.png",
    "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2021-12-25-hint.png",
    "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png",
    "raw/github/puzzlehunt-gsmgio-5btc-puzzle/working/puzzle.png",
]

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1<<20), b""): h.update(block)
    return h.hexdigest()

def png_chunks(path: Path):
    out=[]
    with path.open("rb") as f:
        if f.read(8) != b"\x89PNG\r\n\x1a\n": return [{"error":"not PNG signature"}]
        while True:
            head=f.read(8)
            if len(head)<8: break
            n,typ=struct.unpack(">I4s",head)
            data=f.read(n); crc=f.read(4)
            if len(data)!=n or len(crc)!=4: out.append({"error":"truncated chunk"}); break
            item={"type":typ.decode("latin1"),"length":n,
                  "crc_valid":(zlib.crc32(typ+data)&0xffffffff)==struct.unpack(">I",crc)[0]}
            if typ in (b"IHDR",):
                w,h,depth,color,comp,flt,inter=struct.unpack(">IIBBBBB",data)
                item["ihdr"]={"width":w,"height":h,"bit_depth":depth,"color_type":color,
                              "compression":comp,"filter":flt,"interlace":inter}
            elif typ in (b"tEXt",b"zTXt",b"iTXt"):
                item["text_preview"]=data[:256].decode("latin1","replace")
            out.append(item)
            if typ==b"IEND": break
    return out

def inspect(path: Path):
    with Image.open(path) as im:
        im.load()
        rgb=im.convert("RGB")
        px=list(rgb.getdata())
        colors=Counter(px)
        w,h=rgb.size
        channel=[]
        for c in range(3):
            vals=[p[c] for p in px]
            channel.append({"min":min(vals),"max":max(vals),
                "mean":round(sum(vals)/len(vals),6),
                "lsb_ones":sum(v&1 for v in vals),
                "lsb_zeros":sum(1-(v&1) for v in vals)})
        # Exact horizontal/vertical pixel transition counts; no resampling.
        row_trans=[]; col_trans=[]
        for y in range(h):
            row_trans.append(sum(px[y*w+x]!=px[y*w+x-1] for x in range(1,w)))
        for x in range(w):
            col_trans.append(sum(px[y*w+x]!=px[(y-1)*w+x] for y in range(1,h)))
        return {"path":str(path.relative_to(ROOT)),"sha256":sha256(path),
            "file_bytes":path.stat().st_size,"format":im.format,"mode":im.mode,
            "size":[w,h],"aspect_ratio":round(w/h,8),"info_keys":sorted(im.info.keys()),
            "icc_profile_bytes":len(im.info.get("icc_profile",b"")),
            "exif_bytes":len(im.info.get("exif",b"")),
            "distinct_rgb_colors":len(colors),
            "top_20_rgb":[{"rgb":list(k),"count":v} for k,v in colors.most_common(20)],
            "channels":channel,
            "horizontal_transition_total":sum(row_trans),
            "vertical_transition_total":sum(col_trans),
            "row_transition_min_max":[min(row_trans),max(row_trans)],
            "column_transition_min_max":[min(col_trans),max(col_trans)],
            "png_chunks":png_chunks(path)}

def main():
    paths=[ROOT/n for n in TARGETS]
    missing=[str(p) for p in paths if not p.is_file()]
    if missing: raise SystemExit("Missing required preserved source(s): "+", ".join(missing))
    results=[inspect(p) for p in paths]
    corpus=[]
    for p in sorted(CORPUS.glob("*.png")):
        corpus.append({"path":str(p.relative_to(ROOT)),"sha256":sha256(p),"bytes":p.stat().st_size})
    by_hash={}
    for x in corpus: by_hash.setdefault(x["sha256"],[]).append(x["path"])
    duplicates=[v for v in by_hash.values() if len(v)>1]
    output={"experiment":"144","scope":"native-resolution image/file forensics only",
        "inputs":results,"hint_png_corpus_count":len(corpus),
        "exact_duplicate_groups":duplicates,
        "limitations":["No semantic interpretation or OCR performed.",
          "No crop/rotation/threshold variants tested.",
          "No cryptographic candidates generated; no cipher or prize gate run."]}
    out=ROOT/"experiments/144-rabbit-second-door-native-forensics/results.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"experiment":144,"inputs":len(results),
        "corpus_pngs":len(corpus),"duplicate_groups":len(duplicates),
        "results_path":str(out)},indent=2))
if __name__=="__main__": main()
