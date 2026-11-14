"""Build a draft Japanese Strong's concordance from the Kougo-yaku alignment.

Reads   data/kougo-align/kougo-nt-alignment.jsonl (scripts/kougo_align_check.py --all --build)
        data/kougo-align/input/*.jsonl (Greek words, for lemma totals)
Writes  data/kougo-align/concordance/by-strongs.json   Strong's -> Japanese renderings, counts, verses
        data/kougo-align/concordance/by-japanese.json  Japanese rendering -> Strong's numbers, counts
        data/kougo-align/concordance/summary.tsv       one row per Strong's number: total, linked, top renderings

Every number here comes from a machine draft that no person has reviewed.
A rendering is the Japanese run as printed in the verse (inflected form), not a dictionary form.
Links that join several Greek words (N+M) are counted under each of those words and marked "joint".
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "kougo-align"


def base(strong):
    """G2424G -> G2424 (STEPBible's extended letters are kept in 'ext')."""
    return strong[:5] if len(strong) > 5 and strong[5:].isalpha() else strong


def main():
    lemma_total = Counter()
    gloss = {}
    for path in sorted((D / "input").glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            for g in json.loads(line)["greek"]:
                lemma_total[g["s"]] += 1
                gloss.setdefault(g["s"], Counter())[g["g"].strip(".,;:·[]<> ").lower()] += 1
    by_s = defaultdict(lambda: {"renderings": defaultdict(lambda: {"n": 0, "joint": 0, "refs": []})})
    by_j = defaultdict(Counter)
    linked = Counter()
    verses = 0
    for line in (D / "kougo-nt-alignment.jsonl").read_text(encoding="utf-8").splitlines():
        v = json.loads(line)
        verses += 1
        for link in v["links"]:
            text = "…".join(link["ja"])
            for s in link["s"]:
                r = by_s[s]["renderings"][text]
                r["n"] += 1
                if len(link["s"]) > 1:
                    r["joint"] += 1
                if len(r["refs"]) < 400:
                    r["refs"].append(v["ref"])
                by_j[text][s] += 1
                linked[s] += 1
    out = D / "concordance"
    out.mkdir(exist_ok=True)
    s_json = {}
    rows = []
    for s in sorted(lemma_total):
        rend = by_s[s]["renderings"] if s in by_s else {}
        ordered = sorted(rend.items(), key=lambda kv: (-kv[1]["n"], kv[0]))
        top_gloss = gloss[s].most_common(1)[0][0] if s in gloss else ""
        s_json[s] = {"gloss": top_gloss, "total": lemma_total[s], "linked": linked[s],
                     "renderings": [dict(ja=k, **val) for k, val in ordered]}
        rows.append([s, top_gloss, str(lemma_total[s]), str(linked[s]),
                     " / ".join(f"{k} {val['n']}" for k, val in ordered[:8])])
    (out / "by-strongs.json").write_text(json.dumps(s_json, ensure_ascii=False), encoding="utf-8")
    (out / "by-japanese.json").write_text(
        json.dumps({k: dict(c.most_common()) for k, c in sorted(by_j.items())}, ensure_ascii=False),
        encoding="utf-8")
    with open(out / "summary.tsv", "w", encoding="utf-8") as f:
        f.write("strongs\tgloss\tgreek_words\tlinked\ttop_renderings (draft)\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    total, got = sum(lemma_total.values()), sum(linked.values())
    print(f"verses in alignment: {verses}; Strong's numbers: {len(lemma_total)}; "
          f"Greek words linked: {got} of {total} in the whole NT; Japanese renderings: {len(by_j)}")


if __name__ == "__main__":
    sys.exit(main())
