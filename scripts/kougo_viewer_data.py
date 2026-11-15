"""Write the data file for the Kougo-yaku Strong's concordance page (frontends/kougo-concordance/).

Reads   data/kougo-align/kougo-nt-alignment.jsonl, data/kougo-align/input/*.jsonl, data/raw/tagnt-*.txt
Writes  frontends/kougo-concordance/data.json
        {"v": [[ref, ja, [[strongs, start, end, greek_form], ...]], ...],     every verse with its links
         "l": {strongs: [lemma, gloss, total, linked], ...},                  every Strong's number
         "meta": {...}}
A link with pieces (|) gives one entry per piece. A link that points into a neighbouring verse is stored on
that neighbouring verse, so the highlight lands where the Japanese is printed.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "kougo-align"
OUT = ROOT / "frontends" / "kougo-concordance" / "data.json"
LINE = re.compile(r"^([A-Z1-3][A-Za-z]{2})\.(\d+)\.(\d+)(?:[\[{(][^#]*)?#(\d+)=(\S+)$")


def lemmas():
    lem, gl = {}, {}
    for name in ("tagnt-mat-jhn.txt", "tagnt-act-rev.txt"):
        for line in (ROOT / "data" / "raw" / name).read_text(encoding="utf-8").splitlines():
            cols = line.split("\t")
            if len(cols) < 5 or not LINE.match(cols[0]):
                continue
            s = cols[3].split("=")[0].strip()
            form, _, gloss = cols[4].partition("=")
            lem.setdefault(s, Counter())[form.strip()] += 1
            gl.setdefault(s, Counter())[gloss.strip()] += 1
    return {s: (c.most_common(1)[0][0], gl[s].most_common(1)[0][0]) for s, c in lem.items()}


def main():
    lem = lemmas()
    form_of = {}
    total = Counter()
    for p in sorted((D / "input").glob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            for g in r["greek"]:
                total[g["s"]] += 1
                form_of[(r["ref"], g["i"])] = g["w"].strip(".,;:·")
    rows = [json.loads(l) for l in (D / "kougo-nt-alignment.jsonl").read_text(encoding="utf-8").splitlines()]
    idx = {r["ref"]: i for i, r in enumerate(rows)}
    verses = [[r["ref"], r["ja"], []] for r in rows]
    linked = Counter()
    for r in rows:
        for link in r["links"]:
            target = verses[idx[link.get("in", r["ref"])]]
            for n, s in zip(link["g"], link["s"]):
                linked[s] += 1
                for a, b in link["spans"]:
                    target[2].append([s, a, b, form_of.get((r["ref"], n), "")])
    for v in verses:
        v[2].sort(key=lambda x: (x[1], x[2]))
    lx = {s: [lem.get(s, ("", ""))[0], lem.get(s, ("", ""))[1], total[s], linked[s]] for s in sorted(total)}
    meta = {"verses": len(verses), "greek_words": sum(total.values()), "linked": sum(linked.values()),
            "status": "draft"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"v": verses, "l": lx, "meta": meta}, ensure_ascii=False, separators=(",", ":")),
                   encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {OUT.stat().st_size // 1024} KB, {meta}")


if __name__ == "__main__":
    sys.exit(main())
