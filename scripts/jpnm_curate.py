#!/usr/bin/env python3
"""Second-pass edits to a findings file, kept as an audit trail.
Usage: python3 -I scripts/jpnm_curate.py MRK-03 '<json list of edits>'
Each edit: {"verse":19,"match":"<substring of current>","set":{field:value,...}}
Use set {"drop":true,"drop_reason":"..."} to drop a row without deleting it.
"""
import json, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "data" / "jpnm-review" / "findings" / (sys.argv[1] + ".jsonl")
rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
for e in json.loads(sys.argv[2]):
    hit = [r for r in rows if r["verse"] == e["verse"] and e.get("match", "") in r["current"]]
    assert len(hit) == 1, ("no unique match", e, len(hit))
    hit[0].update(e["set"]); hit[0]["second_pass"] = True
p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
print(sys.argv[1], len(rows), "rows,", sum(1 for r in rows if r.get("drop")), "dropped")
