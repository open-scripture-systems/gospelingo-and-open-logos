#!/usr/bin/env python3
"""Check each draft suggestion against edition data, and export the review page data.

For every row in data/jpnm-review/findings/<BOOK>-*.jsonl:
- cited Strong's numbers (G####) are looked up in the Robinson-Pierpont verse (data/raw/byz-rp);
- STEPBible TAGNT word lists (data/ows.sqlite tables word and variant_word, which mark each word's
  editions) give the words only the Byzantine text has and the words only NA28 has in that verse;
- a row that says it "follows the critical text" is confirmed only if that verse has an edition
  difference touching a cited word.
Run: python3 -I scripts/jpnm_evidence.py MRK
Writes frontends/jpnm-review/data-<book>.json and prints a summary.
"""
import json, re, sqlite3, sys, pathlib, hashlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REV = ROOT / "data" / "jpnm-review"
TAG = {"MRK": "Mrk", "JHN": "Jhn"}


def num(s):
    m = re.match(r"G0*(\d+)", s or "")
    return m.group(1) if m else None


def verses(book):
    out = {}
    for p in sorted(REV.glob(book + "-*.md")):
        key = None
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"## \w+ (\d+):(\d+)", line)
            if m: key = (int(m.group(1)), int(m.group(2))); out[key] = {"notes": []}; continue
            for tag, f in (("GRK: ", "rp"), ("JPNM: ", "jpnm"), ("KOUGO: ", "kougo"), ("WEB: ", "web")):
                if line.startswith(tag): out[key][f] = line[len(tag):]
            if line.startswith("JPNM-NOTE: "): out[key]["notes"].append(line[11:])
    return out


def main(book):
    db = sqlite3.connect(ROOT / "data" / "ows.sqlite")
    vs = verses(book)
    rows, stats = [], {"rows": 0, "critical_claims": 0, "critical_confirmed": 0, "cited_missing": 0}
    for p in sorted((REV / "findings").glob(book + "-*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if not line.strip(): continue
            r = json.loads(line)
            if r.get("drop"): continue
            ch, v = r["chapter"], r["verse"]
            V = vs[(ch, v)]
            words = []
            for t in ("word", "variant_word"):
                for wn, g, tr, gl, st, mo, lem, lg, ed, mv, sv in db.execute(
                        "select wn,greek,translit,gloss_en,strongs,morph,lemma,lex_gloss,editions,meaning_var,spelling_var from %s "
                        "where book=? and ch=? and vs=?" % t, (TAG[book], ch, v)):
                    words.append({"wn": wn, "g": g, "tr": tr, "gl": gl, "s": num(st), "m": mo, "lem": lem,
                                  "lg": lg, "byz": "Byz" in ed, "na": "NA28" in ed, "var": (mv or "").strip(), "spv": (sv or "").strip()})
            words.sort(key=lambda w: (w["wn"], not w["byz"]))
            rp_nums = set(re.findall(r" (\d+) \{", V["rp"]))
            cited = list(dict.fromkeys(re.findall(r"G0*(\d+)", r["reason"])))
            byz_only = [w for w in words if w["byz"] and not w["na"]]
            na_only = [w for w in words if w["na"] and not w["byz"]]
            checks = {"cited": [{"s": s, "in_rp": s in rp_nums} for s in cited]}
            claim = bool(re.search(r"critical|NU|NA", r["reason"]))
            touched = {w["s"] for w in byz_only + na_only}
            for w in words:
                if "Byz" in w["var"]:
                    touched |= {w["s"]} | set(re.findall(r"G0*(\d+)=", w["var"]))
            strong = claim and bool(touched & set(cited))
            checks.update(critical_claim=claim, edition_diff=bool(byz_only or na_only or any("Byz" in w["var"] for w in words)), cited_word_differs=strong)
            stats["rows"] += 1
            stats["critical_claims"] += claim
            stats["critical_confirmed"] += strong
            stats["cited_missing"] += any(not c["in_rp"] for c in checks["cited"])
            rid = hashlib.sha1(("%s|%d|%d|%s" % (book, ch, v, r["current"])).encode()).hexdigest()[:12]
            rows.append({"id": rid, "book": book, "ch": ch, "v": v, "cat": r["category"], "conf": r["confidence"],
                         "current": r["current"], "better": r["better"], "reason": r["reason"],
                         "jpnm": V["jpnm"], "rp": V["rp"], "notes": V["notes"], "kougo": V.get("kougo", ""), "web": V.get("web", ""),
                         "words": words, "byz_only": [w["wn"] for w in byz_only], "na_only": [w["wn"] for w in na_only],
                         "checks": checks})
    rows.sort(key=lambda r: (r["ch"], r["v"]))
    out = ROOT / "frontends" / "jpnm-review"; out.mkdir(parents=True, exist_ok=True)
    (out / ("data-%s.json" % book.lower())).write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    print(book, stats)
    for r in rows:
        c = r["checks"]
        bad = [x["s"] for x in c["cited"] if not x["in_rp"]]
        if (c["critical_claim"] and not c["cited_word_differs"]) or bad:
            print("  CHECK %d:%d %s | claim-confirmed=%s missing-from-RP=%s | %s" % (
                r["ch"], r["v"], r["conf"], c["cited_word_differs"], bad, r["reason"][:110]))


if __name__ == "__main__":
    for b in sys.argv[1:] or ["MRK"]:
        main(b)
