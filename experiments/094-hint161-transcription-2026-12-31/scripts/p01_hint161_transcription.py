"""Recover the 161 binary tokens from the creator's 2023-02-23 image.

This is a source-transcription audit, not a cipher search. It runs three
Tesseract page-segmentation modes on the same fixed text crop, normalizes
common OCR confusions, and compares the exact token sequences. No 7x23
matrix interpretation or decoding is applied.
"""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageOps
import pytesseract

ROOT=Path(__file__).resolve().parents[3]
EXP=Path(__file__).resolve().parents[1]
IMAGE=ROOT/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2023-02-23.png"
OUT=EXP/"results"/"p01_hint161_transcription_report.json"
EXPECTED=161
LOW_BITS="110"

def normalize_line(line):
    line=line.upper().replace("O","0").replace("Q","0")
    line=line.replace("I","1").replace("L","1").replace("|","1")
    return "".join(ch for ch in line if ch in "01")

def read_tokens(image, psm):
    config=f"--psm {psm} -c tessedit_char_whitelist=01 -c preserve_interword_spaces=1"
    raw=pytesseract.image_to_string(image,config=config)
    rows=[]
    for line in raw.splitlines():
        bits=normalize_line(line)
        if not bits:
            continue
        # Displayed rows contain 5 eight-bit tokens (final row contains 1).
        if len(bits)%8:
            rows.append({"bits":bits,"length":len(bits),"valid":False})
            continue
        rows.append({"bits":bits,"length":len(bits),"valid":True})
    tokens=[]
    for row in rows:
        if row["valid"]:
            bits=row["bits"]
            tokens.extend(bits[i:i+8] for i in range(0,len(bits),8))
    return raw,rows,tokens

def main():
    if not IMAGE.is_file():
        raise FileNotFoundError(IMAGE)
    original=Image.open(IMAGE).convert("RGB")
    # Exact message bubble content region; excludes Telegram chrome and
    # decorative wallpaper while retaining all token rows.
    crop=original.crop((48,58,568,842))
    gray=ImageOps.grayscale(crop)
    enhanced=ImageOps.autocontrast(gray)
    enhanced=ImageEnhance.Contrast(enhanced).enhance(1.8)
    enhanced=enhanced.resize((enhanced.width*3,enhanced.height*3))
    enhanced=enhanced.filter(ImageFilter.SHARPEN)
    modes={}
    for psm in (6,4,11):
        raw,rows,tokens=read_tokens(enhanced,psm)
        modes[str(psm)]={
            "raw_ocr":raw,
            "row_count":len(rows),
            "row_lengths":[r["length"] for r in rows],
            "invalid_rows":[r for r in rows if not r["valid"]],
            "token_count":len(tokens),
            "tokens":tokens,
            "sha256":"".join(tokens) and hashlib.sha256("".join(tokens).encode("ascii")).hexdigest(),
            "all_low3_110":all(t[-3:]==LOW_BITS for t in tokens),
            "all_eight_bits":all(len(t)==8 and set(t)<={"0","1"} for t in tokens),
        }
    token_sets={k:v["tokens"] for k,v in modes.items()}
    exact_agreement=all(v==token_sets["6"] for v in token_sets.values())
    reference=modes["6"]["tokens"]
    mismatches=[]
    for mode,data in modes.items():
        for i,(a,b) in enumerate(zip(reference,data["tokens"])):
            if a!=b:
                mismatches.append({"mode":mode,"index":i,"psm6":a,"other":b})
        if len(data["tokens"])!=len(reference):
            mismatches.append({"mode":mode,"count":len(data["tokens"]),"psm6_count":len(reference)})
    report={
        "experiment":"094-hint161-transcription-2026-12-31",
        "source_path":"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints/2023-02-23.png",
        "source_sha256":hashlib.sha256(IMAGE.read_bytes()).hexdigest(),
        "source_dimensions":list(original.size),
        "expected_token_count":EXPECTED,
        "ocr_modes":modes,
        "exact_agreement_across_modes":exact_agreement,
        "token_count_matches_expected":len(reference)==EXPECTED,
        "all_low3_bits_110":all(t[-3:]==LOW_BITS for t in reference),
        "all_tokens_eight_binary_bits":all(len(t)==8 and set(t)<={"0","1"} for t in reference),
        "mismatches":mismatches,
        "candidate_transcription":reference,
        "interpretation_limit":"OCR transcription only. Do not treat any 7x23 arrangement, Base32 reading, bit reversal, matrix sum, or prime operation as established by this report."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print("P01 hint161-transcription: "
          f"tokens={len(reference)}/{EXPECTED} "
          f"low3_110={report['all_low3_bits_110']} "
          f"modes_agree={exact_agreement} "
          f"mismatches={len(mismatches)}")
    # Exit 0 on successful extraction; disagreement is recorded for manual review.
    return 0 if len(reference)==EXPECTED and report["all_tokens_eight_binary_bits"] else 1

if __name__=="__main__":
    raise SystemExit(main())
