#!/usr/bin/env python3
"""Evidence-only crosswalk from historical v1-v78 to repository artifacts."""
from __future__ import annotations
import json, re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
LOG = ROOT / "experiments/069-prime-balance-2026-10-13/sources/docs/ATTEMPT_LOG.md"
OUT = Path(__file__).with_name("crosswalk.json")
REPORT = Path(__file__).with_name("REPORT.md")
EXT = r"(?:json|py|md|txt|csv|tsv|sha256|bin|png|zip|yml|yaml|ipynb)"
FILE_RE = re.compile(r"(?<![\w.-])(?:\.\.?/)?[\w./ -]+\." + EXT + r"\b", re.I)
V_RE = re.compile(r"\bv(\d+)\b", re.I)
RANGE_RE = re.compile(r"\bv(\d+)\s*[–-]\s*v?(\d+)\b", re.I)

def main():
    if not LOG.is_file():
        raise SystemExit(f"historical log missing: {LOG}")
    lines = LOG.read_text(encoding="utf-8").splitlines()
    files = sorted(p for p in ROOT.rglob("*") if p.is_file()
                   and ".git" not in p.parts and "__pycache__" not in p.parts)
    by_name = defaultdict(list)
    for p in files:
        by_name[p.name.lower()].append(p)

    sections = []
    current = {"number": 0, "heading": "Preamble", "lines": []}
    for no, line in enumerate(lines, 1):
        m = re.match(r"^##\s+(\d+)\.\s*(.*)$", line)
        if m:
            if current["lines"]:
                sections.append(current)
            current = {"number": int(m.group(1)), "heading": m.group(2).strip(),
                       "start_line": no, "lines": []}
        current["lines"].append((no, line))
    if current["lines"]:
        sections.append(current)

    v_records = {n: {"v_id": n, "sections": [], "source_lines": [],
                     "references": [], "resolved": [], "missing": []}
                 for n in range(1, 79)}
    all_refs = {}
    for sec in sections:
        for line_no, line in sec["lines"]:
            ids = {int(x) for x in V_RE.findall(line)}
            for lo, hi in RANGE_RE.findall(line):
                ids.update(range(int(lo), int(hi) + 1))
            refs = []
            for token in FILE_RE.findall(line):
                token = token.strip().strip("'\".,;:")
                if token and token not in refs:
                    refs.append(token)
            for n in ids:
                if n not in v_records:
                    continue
                rec = v_records[n]
                label = f'{sec["number"]}. {sec["heading"]}'
                if label not in rec["sections"]:
                    rec["sections"].append(label)
                rec["source_lines"].append({"line": line_no, "text": line.strip()})
                for token in refs:
                    if token not in rec["references"]:
                        rec["references"].append(token)
            for token in refs:
                all_refs.setdefault(token, {"token": token, "resolved": []})
                normalized = token.replace("\\", "/").lstrip("./")
                candidates = []
                for p in (ROOT / normalized,
                          ROOT / "experiments/069-prime-balance-2026-10-13/sources/gsmgio-5btc-puzzle-master" / normalized,
                          ROOT / "experiments/069-prime-balance-2026-10-13/sources" / normalized):
                    if p.is_file():
                        candidates.append(p)
                if not candidates:
                    candidates = by_name.get(Path(normalized).name.lower(), [])
                for p in candidates:
                    rel = p.relative_to(ROOT).as_posix()
                    if rel not in all_refs[token]["resolved"]:
                        all_refs[token]["resolved"].append(rel)

    for rec in v_records.values():
        for token in rec["references"]:
            for path in all_refs.get(token, {}).get("resolved", []):
                if path not in rec["resolved"]:
                    rec["resolved"].append(path)
            if not all_refs.get(token, {}).get("resolved"):
                rec["missing"].append(token)
        rec["status"] = ("NO_REFERENCE_IN_LOG" if not rec["references"] else
                         "EXACT_OR_BASENAME_MATCH" if rec["resolved"] else
                         "UNRESOLVED_REFERENCE")

    modern_dirs = sorted(p.name for p in (ROOT / "experiments").iterdir()
                         if p.is_dir() and re.match(r"^\d{3}-", p.name))
    refs = list(all_refs.values())
    resolved_count = sum(bool(x["resolved"]) for x in refs)
    report_lines = [
        "# Experiment 143 — historical attempt crosswalk", "",
        "Generated from the committed historical ATTEMPT_LOG. Only exact-path and",
        "basename matches are accepted; no semantic mapping is asserted.", "",
        "## Inventory",
        f"- Historical log: {LOG.relative_to(ROOT)} ({len(lines)} lines).",
        "- Historical ID index: v1-v78 (78 records).",
        f"- Modern experiment directories present: {len(modern_dirs)}.",
        f"- Distinct file references parsed: {len(refs)}.",
        f"- References with an exact/basename match: {resolved_count}.",
        f"- References unresolved in this branch snapshot: {len(refs)-resolved_count}.",
        "", "## Per-v status", "",
        "| ID | Sections | References | Resolved | Status |",
        "|---|---:|---:|---:|---|",
    ]
    for n, rec in v_records.items():
        report_lines.append(
            f'| v{n} | {len(rec["sections"])} | {len(rec["references"])} | '
            f'{len(rec["resolved"])} | {rec["status"]} |'
        )
    report_lines += ["", "## Unresolved references", ""]
    report_lines += [f"- {x['token']}" for x in refs if not x["resolved"]]
    report_lines += ["", "## Exact matches", ""]
    report_lines += [f"- {x['token']} -> " + ", ".join(x["resolved"])
                     for x in refs if x["resolved"]]
    payload = {
        "schema": "gsmg-historical-attempt-crosswalk-v1",
        "historical_log": str(LOG.relative_to(ROOT)),
        "historical_log_lines": len(lines),
        "v_range": [1, 78],
        "modern_experiment_directories": modern_dirs,
        "v_records": list(v_records.values()),
        "references": refs,
        "counts": {"v_records": 78, "references": len(refs),
                   "resolved_references": resolved_count,
                   "unresolved_references": len(refs)-resolved_count,
                   "modern_experiment_directories": len(modern_dirs)},
        "limitations": [
            "Exact/basename match does not prove equivalence to a historical v-entry.",
            "A matching filename does not prove script execution or artifact completeness.",
            "Unresolved means absent from this branch snapshot, not necessarily upstream history.",
            "No candidate generation, cryptographic operation, or prize-key test is performed."
        ]
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    REPORT.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print(json.dumps(payload["counts"], sort_keys=True))
    print("report=" + str(REPORT.relative_to(ROOT)))
    print("json=" + str(OUT.relative_to(ROOT)))

if __name__ == "__main__":
    main()
