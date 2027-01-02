"""P01: fixed prime-residue association test on original Bifid source positions."""
from __future__ import annotations
import hashlib, json, math, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
PRIMARY = ROOT / "raw/web/live/salphaseion/response.bin"
ORDER = ROOT / "experiments/072-prime-bit-selector-2026-10-14/order_report.json"
OUT = HERE / "results/p01_prime_residue_report.json"
TRIALS = 10_000
SEED = 20261231
PRIMES = (2, 3, 5, 7)
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def square(key):
    return key + "".join(c for c in ALPHABET if c not in key)

def decode(text, sq):
    coords = [v for ch in text for v in divmod(sq.index(ch), 5)]
    n = len(text)
    return "".join(sq[5*r+c] for r,c in zip(coords[:n], coords[n:]))

def chi(values, groups):
    values=np.asarray(values,dtype=int); groups=np.asarray(groups,dtype=int)
    nv=int(values.max())+1; ng=int(groups.max())+1
    tab=np.bincount(groups*nv+values,minlength=ng*nv).reshape(ng,nv)
    tab=tab[tab.sum(1)>0]
    tab=tab[:,tab.sum(0)>0]
    expected=tab.sum(1)[:,None]*tab.sum(0)[None,:]/tab.sum()
    return float(((tab-expected)**2/expected).sum())

def build():
    raw=PRIMARY.read_bytes()
    expected_sha="a83d3de7810f26b19b4965339b76d403e44f6b6877e5d7de2555480ca1779d77"
    digest=hashlib.sha256(raw).hexdigest()
    assert digest==expected_sha, (digest,expected_sha)
    ta=re.findall(rb"<textarea[^>]*>(.*?)</textarea>",raw,re.S)[0]
    compact=b"".join(ta.split()).decode("ascii").upper()
    lead,tail=compact[:91],compact[195:765]
    key="".join(dict.fromkeys(lead)); sq=square(key)
    decoded=decode(tail,sq)
    assert len(tail)==570 and decoded.startswith("BTCSEED")
    rows=[]
    for i in range(285):
        a,b=tail[i],tail[285+i]
        ra,ca=divmod(sq.index(a),5); rb,cb=divmod(sq.index(b),5)
        selector=sq[5*ra+rb]; payload=sq[5*ca+cb]
        assert decoded[2*i]==selector and decoded[2*i+1]==payload
        if payload in "IO": continue
        rows.append({"source_pair":i,"source_a":a,"source_b":b,
                     "selector":selector,"payload":payload,
                     "a_rank":sq.index(a),"b_rank":sq.index(b)})
    assert len(rows)==256
    stored=json.loads(ORDER.read_text())
    payload="".join(r["payload"] for r in rows)
    selector="".join(r["selector"] for r in rows)
    assert payload==stored["payload"] and selector==stored["selector"]
    return digest,rows,payload,selector

def main():
    digest,rows,payload,selector=build()
    objects={
      "full256":list(range(256)),
      "after_Z":[i for i,r in enumerate(rows) if r["source_pair"]>=49],
    }
    specs={
      "post_bifid_payload":lambda r:ord(r["payload"]),
      "pre_bifid_source_A":lambda r:r["a_rank"],
      "pre_bifid_source_B":lambda r:r["b_rank"],
    }
    tests=[]
    for obj,idxs in objects.items():
        chosen=[rows[i] for i in idxs]
        source=np.array([r["source_pair"] for r in chosen],dtype=int)
        features={name:np.array([fn(r) for r in chosen],dtype=int) for name,fn in specs.items()}
        for p in PRIMES:
            groups=source%p
            for feat,values in features.items():
                tests.append({"object":obj,"prime_modulus":p,"feature":feat,
                              "size":len(chosen),"observed_chi2":chi(values,groups)})
    # One joint row permutation per object/trial, shared across all three
    # features, preserving their within-row dependence.
    rng=np.random.default_rng(SEED)
    exceed={i:0 for i in range(len(tests))}
    null_stats=np.zeros((TRIALS,len(tests)),dtype=float)
    obj_cache={}
    for obj,idxs in objects.items():
        chosen=[rows[i] for i in idxs]
        source=np.array([r["source_pair"] for r in chosen],dtype=int)
        classes=np.array([r["selector"] for r in chosen])
        segments=(source>=49).astype(int)
        cells={}
        for i,(seg,cl) in enumerate(zip(segments,classes)):
            cells.setdefault((int(seg),str(cl)),[]).append(i)
        perm_cells=[np.asarray(v,dtype=int) for v in cells.values()]
        features={name:np.array([fn(r) for r in chosen],dtype=int) for name,fn in specs.items()}
        obj_cache[obj]=(source,features,perm_cells)
    by_obj={obj:[i for i,t in enumerate(tests) if t["object"]==obj] for obj in objects}
    for _ in range(TRIALS):
        trial_stats=[]
        for obj,(source,features,perm_cells) in obj_cache.items():
            perm=np.arange(len(source))
            for positions in perm_cells:
                perm[positions]=rng.permutation(positions)
            for ti in by_obj[obj]:
                t=tests[ti]; vals=features[t["feature"]][perm]
                stat=chi(vals,source%t["prime_modulus"])
                trial_stats.append(stat)
                null_stats[_,ti]=stat
                if stat>=t["observed_chi2"]-1e-12: exceed[ti]+=1
    null_mean=null_stats.mean(axis=0)
    null_sd=null_stats.std(axis=0,ddof=1)
    observed_z=np.divide(np.array([t["observed_chi2"] for t in tests])-null_mean,
                         null_sd,out=np.zeros(len(tests)),where=null_sd>0)
    null_z=np.divide(null_stats-null_mean[None,:],null_sd[None,:],
                     out=np.zeros_like(null_stats),where=null_sd[None,:]>0)
    max_z=null_z.max(axis=1)
    result=[]
    for i,t in enumerate(tests):
        adj=int(np.count_nonzero(max_z>=observed_z[i]-1e-12))
        result.append({**t,"exceedances":exceed[i],
                       "p_mc":(exceed[i]+1)/(TRIALS+1),
                       "null_mean":float(null_mean[i]),"null_sd":float(null_sd[i]),
                       "observed_z":float(observed_z[i]),
                       "familywise_exceedances":adj,
                       "p_mc_familywise":(adj+1)/(TRIALS+1)})
    report={
      "agent":"P01","experiment":"088-prime-residue-source-order",
      "status":"REPRODUCTION_PASS","puzzle_status":"NOT_SOLVED",
      "primary_sha256":digest,"counts":{"tail570":570,"source_pairs":285,
        "full256":256,"after_Z":len(objects["after_Z"]),"tests":len(tests),
        "trials":TRIALS},
      "controls":{"payload_matches_072":True,"selector_matches_072":True,
        "chi_square_fixture":chi([0]*12+[1]*4+[0]*4+[1]*12,
                                  [0]*16+[1]*16),
        "fixed_moduli":list(PRIMES),"offset_scan":False},
      "results":result,
      "interpretation_limit":"Conditional position-association diagnostics only; no plaintext, author-intent, or key claim."
    }
    assert report["controls"]["chi_square_fixture"]==8.0
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
