"""P01: test whether the 072 payload order signal predates Bifid recombination.

Primary bytes only; no address derivation or EC math.
"""
from __future__ import annotations
import json, math, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
PRIMARY = ROOT / "raw/web/live/salphaseion/response.bin"
ORDER = ROOT / "experiments/072-prime-bit-selector-2026-10-14/order_report.json"
OUT = HERE / "results/p01_source_order_provenance_report.json"
TRIALS = 10_000
SEED = 20261231
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def square(key):
    return key + "".join(c for c in ALPHABET if c not in key)

def decode(text, sq):
    coords = [v for ch in text for v in divmod(sq.index(ch), 5)]
    n = len(text)
    return "".join(sq[5*r+c] for r,c in zip(coords[:n], coords[n:]))

def chi(values, groups):
    values = np.asarray(values, dtype=int)
    groups = np.asarray(groups, dtype=int)
    nv = int(values.max()) + 1
    ng = int(groups.max()) + 1
    tab = np.bincount(groups * nv + values, minlength=ng*nv).reshape(ng,nv)
    active = tab.sum(1)>0
    cols = tab.sum(0)>0
    tab = tab[active][:,cols]
    expected = tab.sum(1)[:,None] * tab.sum(0)[None,:] / tab.sum()
    return float(((tab-expected)**2/expected).sum())

def build():
    html = PRIMARY.read_bytes()
    ta = re.findall(rb"<textarea[^>]*>(.*?)</textarea>", html, re.S)[0]
    compact = b"".join(ta.split()).decode("ascii").upper()
    lead, tail = compact[:91], compact[195:765]
    key = "".join(dict.fromkeys(lead))
    sq = square(key)
    out = decode(tail, sq)
    assert len(tail)==570 and len(out)==570 and out.startswith("BTCSEED")
    rows=[]
    for i in range(285):
        a,b=tail[i],tail[285+i]
        ra,ca=divmod(sq.index(a),5)
        rb,cb=divmod(sq.index(b),5)
        selector=sq[5*ra+rb]
        payload=sq[5*ca+cb]
        assert out[2*i]==selector and out[2*i+1]==payload
        if payload in "IO":
            continue
        rows.append({"source_pair":i,"source_a":a,"source_b":b,
                     "ra":ra,"ca":ca,"rb":rb,"cb":cb,
                     "selector":selector,"payload":payload,
                     "selector_cell":5*ra+rb,"payload_cell":5*ca+cb})
    assert len(rows)==256
    return key,sq,rows

def calibrate(values, groups, classes, segments, observed, seed):
    values=np.asarray(values,dtype=int)
    groups=np.asarray(groups,dtype=int)
    classes=np.asarray(classes)
    segments=np.asarray(segments)
    cells={}
    for i,(s,c) in enumerate(zip(segments,classes)):
        cells.setdefault((int(s),str(c)),[]).append(i)
    rng=np.random.default_rng(seed)
    ge=0
    for _ in range(TRIALS):
        shuffled=values.copy()
        for positions in cells.values():
            shuffled[positions]=rng.permutation(shuffled[positions])
        ge += int(chi(shuffled,groups) >= observed-1e-10)
    p=(ge+1)/(TRIALS+1)
    return {"trials":TRIALS,"seed":seed,"exceedances_ge_observed":ge,
            "p_mc":p,"null_resolution":1/(TRIALS+1)}

def main():
    key,sq,rows=build()
    stored=json.loads(ORDER.read_text())
    alphabet="".join(sorted(set(stored["payload"])))
    payload="".join(r["payload"] for r in rows)
    selector="".join(r["selector"] for r in rows)
    assert payload==stored["payload"] and selector==stored["selector"]
    objects={
      "full256":list(range(256)),
      "after_Z":[i for i,r in enumerate(rows) if r["source_pair"]>=49],
    }
    specs={
      "post_bifid_payload":("payload",lambda r:alphabet.index(r["payload"]),23),
      "pre_bifid_source_A":("source_a",lambda r:sq.index(r["source_a"]),25),
      "pre_bifid_source_B":("source_b",lambda r:sq.index(r["source_b"]),25),
      "selector_square_cell":("selector_cell",lambda r:r["selector_cell"],25),
      "payload_square_cell":("payload_cell",lambda r:r["payload_cell"],25),
    }
    # Independent hand-check: [[12,4],[4,12]] has Pearson chi-square 8.
    fixture=chi([0]*12+[1]*4+[0]*4+[1]*12,[0]*16+[1]*16)
    assert fixture==8.0
    results=[]
    for obj_i,(name,idxs) in enumerate(objects.items()):
        selected=[rows[i] for i in idxs]
        groups=np.array([i//16 for i in idxs],dtype=int)
        classes=np.array([r["selector"] for r in selected])
        segments=np.array([int(r["source_pair"]>=49) for r in selected])
        for feat_i,(feat,(field,fn,nvals)) in enumerate(specs.items()):
            vals=np.array([fn(r) for r in selected],dtype=int)
            observed=chi(vals,groups)
            null=calibrate(vals,groups,classes,segments,observed,
                           SEED+obj_i*100+feat_i)
            results.append({"object":name,"feature":feat,"size":len(selected),
                            "value_alphabet_size":nvals,"observed_chi2":observed,
                            "calibration":null})
    full_payload=next(x for x in results if x["object"]=="full256" and x["feature"]=="post_bifid_payload")
    expected=414.9997557997558
    reproduced=math.isclose(full_payload["observed_chi2"],expected,rel_tol=1e-6,abs_tol=1e-8)
    report={
      "agent":"P01","experiment":"087-bifid-source-order-provenance",
      "status":"REPRODUCTION_PASS" if reproduced else "REPRODUCTION_FAIL",
      "puzzle_status":"NOT_SOLVED",
      "primary_sha256":__import__("hashlib").sha256(PRIMARY.read_bytes()).hexdigest(),
      "lead_key":key,"bifid_square_rows":[sq[i:i+5] for i in range(0,25,5)],
      "counts":{"tail570":570,"source_pairs":285,"kept_after_IO":256,
                "full256":256,"after_Z":len(objects["after_Z"]),"features":len(specs),
                "trials_per_measurement":TRIALS},
      "controls":{"chi_square_fixture":fixture,"payload_exactly_matches_order_report":payload==stored["payload"],
                  "selector_exactly_matches_order_report":selector==stored["selector"],
                  "full256_payload_statistic_expected":expected,
                  "full256_payload_statistic_observed":full_payload["observed_chi2"],
                  "full256_payload_statistic_reproduced":reproduced},
      "results":results,
      "interpretation_limit":"Conditional structural diagnostics only; no key derivation, no EC operations, no global significance claim."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n")
    # Emit the complete, compact measurement table to CI logs as well as the
    # artifact, so provenance analysis does not depend on downloading a ZIP.
    print(json.dumps({
        "status": report["status"],
        "after_Z": len(objects["after_Z"]),
        "measurements": len(results),
        "hits": 0,
        "results": [
            {
                "object": item["object"],
                "feature": item["feature"],
                "size": item["size"],
                "observed_chi2": item["observed_chi2"],
                "exceedances": item["calibration"]["exceedances_ge_observed"],
                "p_mc": item["calibration"]["p_mc"],
                "trials": item["calibration"]["trials"],
            }
            for item in results
        ],
    }, sort_keys=True))
    return 0 if reproduced else 1

if __name__=="__main__":
    raise SystemExit(main())
