"""Bounded test of Bifid period 24 motivated by the 27 -> 24 row-coordinate checksum."""
from __future__ import annotations
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/084-matrixsum-yinyang-72-2026-12-30"))
sys.path.insert(0, str(ROOT / "experiments/074-oracle-recheck-2026-11-29/scripts"))
import matrixsum_probe as M
import oracle_verified as O

TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe": "prize-main",
    "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa": "prize-halving",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9": "third-door",
}
PRIMES = {2, 3, 5, 7}

def main():
    matrix, rows, cols = M.extract_matrix()
    architect = (ROOT / "experiments/069-prime-balance-2026-10-13/architect.bin").read_text(encoding="ascii").strip()
    mask = [v for row in matrix for v in row]
    source = architect[276:472]
    assert len(mask) == len(source) == 196
    one_records = [{"cell": i, "letter": source[i]} for i, bit in enumerate(mask) if bit == 1]
    zero_records = [{"cell": i, "letter": source[i]} for i, bit in enumerate(mask) if bit == 0]
    surplus = []
    for col in sorted(PRIMES):
        one_col = [x for x in one_records if x["cell"] % 14 + 1 == col and x["letter"] in "BCEG"]
        zero_col = [x for x in zero_records if x["cell"] % 14 + 1 == col and x["letter"] in "BCEG"]
        oc, zc = Counter(x["letter"] for x in one_col), Counter(x["letter"] for x in zero_col)
        if len(one_col) > len(zero_col):
            for letter in "BCEG":
                surplus.extend([x for x in one_col if x["letter"] == letter][:max(0, oc[letter]-zc[letter])])
    surplus.sort(key=lambda x: x["cell"])
    assert "".join(x["letter"] for x in surplus) == "EEBEE"
    assert [(x["cell"]//14+1, x["cell"]%14+1) for x in surplus] == [(2,2),(4,5),(5,3),(6,5),(10,5)]
    surplus_ids = {x["cell"] for x in surplus}
    one96 = "".join(x["letter"] for x in one_records if x["cell"] not in surplus_ids)
    moved_b = next(x for x in surplus if x["letter"] == "B")
    insertion = sum(1 for x in zero_records if x["cell"] < moved_b["cell"])
    zero96 = "".join(x["letter"] for x in zero_records)
    zero96 = zero96[:insertion] + "B" + zero96[insertion:]
    zero_c_cell = 2*14+2
    assert mask[zero_c_cell] == 0 and source[zero_c_cell] == "C"
    zero_index = sum(1 for x in zero_records if x["cell"] < zero_c_cell)
    zero96_c0 = zero96[:zero_index] + "0" + zero96[zero_index+1:]
    assert len(one96) == len(zero96) == len(zero96_c0) == 96
    a1 = lambda s: sum(ord(ch)-64 for ch in s if "A" <= ch <= "Z")
    row_sum = sum(x["cell"]//14+1 for x in surplus)
    assert row_sum == 27
    assert a1(zero96)-a1(one96) == 27
    assert a1(zero96_c0)-a1(one96) == 24
    assert row_sum - 3 == 24

    candidates = {
        "one96": one96,
        "zero96": zero96,
        "zero96_C_to_ascii0": zero96_c0,
        "one96_then_zero96": one96 + zero96,
        "zero96_then_one96": zero96 + one96,
    }
    keys = ["DBIFHCEGA", "ECGAHBDIF"]
    results, hits = [], []
    for label, raw in candidates.items():
        letters = re.sub(r"[^A-Z]", "", raw.upper())
        for key in keys:
            for reverse in (False, True):
                text = letters[::-1] if reverse else letters
                if len(text) % 24:
                    continue
                decoded = M.bifid_decode(text, key, 24)
                readings = {
                    "sha256": hashlib.sha256(decoded.encode()).digest(),
                    "double_sha256": hashlib.sha256(hashlib.sha256(decoded.encode()).digest()).digest(),
                }
                if len(decoded) >= 32:
                    readings["first32_ascii"] = decoded[:32].encode()
                    readings["last32_ascii"] = decoded[-32:].encode()
                rec = {
                    "input": label, "key": key, "reverse": reverse,
                    "input_length": len(text), "decoded_sha256": hashlib.sha256(decoded.encode()).hexdigest(),
                    "decoded_prefix_48": decoded[:48],
                    "readings": {}, "hits": [],
                }
                for name, material in readings.items():
                    if len(material) != 32 or not O.is_valid_scalar(material):
                        rec["readings"][name] = {"valid_scalar": False}
                        continue
                    addresses = O.addresses_from_material(material)
                    rec["readings"][name] = {"valid_scalar": True, "addresses": addresses}
                    for serialization, address in addresses.items():
                        if address in TARGETS:
                            hit = {"input":label,"key":key,"reverse":reverse,"reading":name,
                                   "serialization":serialization,"target":TARGETS[address],"address":address}
                            rec["hits"].append(hit); hits.append(hit)
                results.append(rec)

    known_tail = "".join(re.search(r"<textarea[^>]*>(.*?)</textarea>", (ROOT/"raw/web/live/salphaseion/response.bin").read_text(encoding="utf-8"), re.S).group(1).split()).upper()[195:765]
    control = M.bifid_decode(known_tail, "DBIFHCEGA", len(known_tail))
    assert len(known_tail) == 570 and control.startswith("BTCSEED")
    report = {
        "experiment":"bifid-period24-row-check-2026-12-30",
        "motivation":{
            "surplus_cells":[{"row":x["cell"]//14+1,"column":x["cell"]%14+1,"letter":x["letter"]} for x in surplus],
            "row_coordinate_sum":row_sum,
            "zeroed_C_cell":{"row":3,"column":3},
            "one96_a1z26_sum":a1(one96),
            "zero96_a1z26_sum":a1(zero96),
            "zero96_Czero_a1z26_sum":a1(zero96_c0),
            "difference_after_transfer":a1(zero96)-a1(one96),
            "difference_after_C_zero":a1(zero96_c0)-a1(one96),
            "row_sum_minus_C_row":row_sum-3,
            "identity_27":a1(zero96)-a1(one96)==row_sum,
            "identity_24":a1(zero96_c0)-a1(one96)==row_sum-3,
        },
        "period":24,
        "keys":keys,
        "candidate_inputs":{k:{"length":len(v),"sha256":hashlib.sha256(v.encode()).hexdigest()} for k,v in candidates.items()},
        "trial_count":len(results),
        "positive_control":{"known_tail_length":len(known_tail),"decoded_prefix":control[:7],"passed":control.startswith("BTCSEED")},
        "hits":hits,
        "results":results,
        "interpretation_limit":"A zero-hit result closes only period-24 Bifid on the explicitly listed streams, keys, and reversal forms."
    }
    assert report["motivation"]["identity_27"] and report["motivation"]["identity_24"] and report["positive_control"]["passed"]
    out = HERE/"period24_report.json"
    out.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:report[k] for k in ("experiment","motivation","period","keys","candidate_inputs","trial_count","positive_control","hits","interpretation_limit")},indent=2))

if __name__ == "__main__":
    main()
