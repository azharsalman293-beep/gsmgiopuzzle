"""K01: map exact within-class order restriction across the two primary cuts.

No address derivation or EC math. Rebuilds D02 inputs and tests the
pre-registered cuts source_pair >= 10 and >= 49, plus the nested
after_SHA_header -> after_Z relation. A YES is structural, not a key.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
EXP_DIR = Path(__file__).resolve().parents[1]
ORDER_REPORT = ROOT / "experiments/072-prime-bit-selector-2026-10-14/order_report.json"
PRIMARY_PAGE = ROOT / "raw/web/live/salphaseion/response.bin"
OUT = EXP_DIR / "results/k01_cut_relation_map_report.json"
SEED = 20261230
TRIALS = 10000
LABELS = ("B", "C", "D", "E")
BIFID_ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def square(key: str) -> str:
    return key + "".join(c for c in BIFID_ALPHABET if c not in key)

def decode(text: str, sq: str) -> str:
    coordinates = [v for c in text for v in divmod(sq.index(c), 5)]
    n = len(text)
    return "".join(sq[5*r+c] for r, c in zip(coordinates[:n], coordinates[n:]))

def build_inputs():
    page = PRIMARY_PAGE.read_bytes()
    ta = re.findall(rb"<textarea[^>]*>(.*?)</textarea>", page, re.S)[0]
    compact = b"".join(ta.split()).decode("ascii")
    lead, tail = compact[:91].upper(), compact[195:765].upper()
    key = "".join(dict.fromkeys(lead))
    decoded = decode(tail, square(key))
    assert decoded.startswith("BTCSEED")
    keep = [i for i, c in enumerate(decoded[1::2]) if c not in "IO"]
    payload = "".join(decoded[2*i+1] for i in keep)
    selector = "".join(decoded[2*i] for i in keep)
    assert len(payload) == len(selector) == len(keep) == 256
    return payload, selector, keep

def order(indices, values, classes, label):
    chosen = [k for k, c in enumerate(classes) if c == label]
    return [indices[k] for k in sorted(chosen, key=lambda k: (values[k], indices[k]))]

def discordance(a, b):
    rank = {v:i for i,v in enumerate(b)}
    r = [rank[v] for v in a]
    return sum(r[i] > r[j] for i in range(len(r)) for j in range(i+1,len(r)))

def relation(full, sub, labels=LABELS):
    fi, fv, fc = full
    si, sv, sc = sub
    per = []
    for label in labels:
        fo = order(fi, fv, fc, label)
        surviving = set(si)
        restricted = [x for x in fo if x in surviving]
        own = order(si, sv, sc, label)
        d = discordance(restricted, own)
        per.append({"class":label,"full_count":len(fo),"surviving_count":len(own),
                    "discordant_pairs":int(d),"identical":restricted == own})
    total = sum(x["discordant_pairs"] for x in per)
    return per, int(total), "YES" if total == 0 else "NO"

def toy_control():
    # A restriction must preserve order; swapping values in the subobject
    # at indices 1 and 6 must create exactly two discordances in class X.
    idx=[0,1,2,3,4,5,6,7]
    vals=[1,0,2,0,0,1,2,0]
    cls=["X","X","Y","Y","X","Y","X","Y"]
    keep=[1,2,4,5,6,7]
    sub=(keep,[vals[i] for i in keep],[cls[i] for i in keep])
    yes=relation((idx,vals,cls),sub,("X","Y"))
    changed=vals.copy()
    changed[1],changed[6]=changed[6],changed[1]
    no_sub=(keep,[changed[i] for i in keep],[cls[i] for i in keep])
    no=relation((idx,vals,cls),no_sub,("X","Y"))
    return {"yes_fixture":{"D":yes[1],"verdict":yes[2],"passed":yes[1]==0 and yes[2]=="YES"},
            "no_fixture":{"D":no[1],"verdict":no[2],"per_class":no[0],
                          "passed":no[1]==2 and no[2]=="NO"}}

def calibration(full, sub, observed):
    # Shuffle the sub-object letter assignments within each selector class;
    # compare its induced order with the fixed restricted full-object order.
    fi,fv,fc=full
    si,sv,sc=sub
    fixed={}
    for label in LABELS:
        fo=order(fi,fv,fc,label)
        keep=set(si)
        fixed[label]=[x for x in fo if x in keep]
    groups={label:[k for k,c in enumerate(sc) if c==label] for label in LABELS}
    rng=np.random.default_rng(SEED)
    le=0
    total=0.0
    total_sq=0.0
    for _ in range(TRIALS):
        shuffled=sv.copy()
        for label,positions in groups.items():
            vals=[sv[k] for k in positions]
            perm=rng.permutation(vals)
            for k,v in zip(positions,perm):
                shuffled[k]=int(v)
        d=0
        for label in LABELS:
            positions=groups[label]
            own=[si[k] for k in sorted(positions,key=lambda k:(shuffled[k],si[k]))]
            d+=discordance(fixed[label],own)
        le += int(d <= observed)
        total += d
        total_sq += d*d
    mean=total/TRIALS
    sd=float(np.sqrt(max(0.0,total_sq/TRIALS-mean*mean)))
    return {"trials":TRIALS,"seed":SEED,"exceedances_Dnull_le_Dobs":le,
            "p_value":le/TRIALS,"null_mean":mean,"null_sd":sd}

def main():
    doc=json.loads(ORDER_REPORT.read_text())
    payload,selector,source_pairs=build_inputs()
    construction_ok=(payload==doc["payload"] and selector==doc["selector"])
    alphabet="".join(sorted(set(payload)))
    values=[alphabet.index(c) for c in payload]
    indices=list(range(256))
    masks={
      "full256":[True]*256,
      "after_SHA_header":[p>=10 for p in source_pairs],
      "after_Z":[p>=49 for p in source_pairs],
    }
    expected={"full256":256,"after_SHA_header":247,"after_Z":211}
    objects={}
    for name,mask in masks.items():
        objects[name]=([i for i,m in zip(indices,mask) if m],
                       [v for v,m in zip(values,mask) if m],
                       [c for c,m in zip(selector,mask) if m])
    size_ok={name:len(obj[0])==expected[name] for name,obj in objects.items()}
    pairs=[
      ("full256","after_SHA_header"),
      ("full256","after_Z"),
      ("after_SHA_header","after_Z"),
    ]
    results=[]
    for parent,child in pairs:
        per,d,verdict=relation(objects[parent],objects[child])
        results.append({"parent":parent,"child":child,"per_class":per,
                        "D":d,"verdict":verdict,
                        "calibration":calibration(objects[parent],objects[child],d)})
    controls=toy_control()
    controls["construction_matches_order_report"]=bool(construction_ok)
    controls["object_sizes"]=size_ok
    controls["all_pass"]=bool(construction_ok and all(size_ok.values())
                               and controls["yes_fixture"]["passed"]
                               and controls["no_fixture"]["passed"])
    report={"agent":"K01","experiment":"082-restriction-map-2026-12-30",
            "summary":"K01 cut-relation map: "+", ".join(
              f'{r["parent"]}->{r["child"]} D={r["D"]} {r["verdict"]}'
              for r in results)+f'; controls={controls["all_pass"]}; hits=0',
            "declared_counts":{"objects":3,"relations":3,"classes":4,
                               "calibration_trials_per_relation":TRIALS,"toy_fixtures":2},
            "executed_counts":{"objects":len(objects),"relations":len(results),
                               "classes":len(LABELS),"calibration_trials_per_relation":TRIALS,
                               "toy_fixtures":2},
            "construction":{"payload_matches_order_report":payload==doc["payload"],
                            "selector_matches_order_report":selector==doc["selector"],
                            "cut_definitions":{"after_SHA_header":"source_pair >= 10",
                                               "after_Z":"source_pair >= 49"},
                            "sizes":{k:len(v[0]) for k,v in objects.items()}},
            "results":results,"controls":controls,"hits":[],
            "interpretation_limit":"A YES only proves exact within-class order restriction for these fixed objects; it does not identify the operation that created either cut and does not decode a key."}
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n")
    print(report["summary"])
    return 0 if controls["all_pass"] else 1

if __name__=="__main__":
    sys.exit(main())
