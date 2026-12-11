#!/usr/bin/env python3
"""Count how jpnm renders key Greek terms across the NT review tables.

For each Strong's number below, every verse whose GRK line has that number is checked for the listed
Japanese renderings. A rendering used in only a few verses, or in one book only, is a key-term
question for the translator. Writes research/freedom-bible-key-terms.md.
Run: python3 -I scripts/jpnm_key_terms.py
"""
import collections, glob, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TABLES = ROOT / "data" / "jpnm-review"
OUT = ROOT / "research" / "freedom-bible-key-terms.md"
TERMS = [
    ("1577", "εκκλησια", ["教会", "集会", "会衆", "集まり"]),
    ("5330", "φαρισαιος", ["パリサイ", "ファリサイ"]),
    ("2411", "ιερον", ["神殿", "宮"]),
    ("3485", "ναος", ["神殿", "聖所", "宮"]),
    ("32", "αγγελος", ["御使い", "天使", "使い"]),
    ("1122", "γραμματευς", ["律法学者", "書記"]),
    ("5547", "χριστος", ["キリスト", "メシア"]),
    ("4074", "πετρος", ["ペテロ", "ペトロ"]),
]


def verses():
    for f in sorted(TABLES.glob("*-*.md")):
        for sec in f.read_text(encoding="utf-8").split("\n## ")[1:]:
            lines = sec.split("\n")
            grk = next((l for l in lines if l.startswith("GRK:")), "")
            jp = next((l for l in lines if l.startswith("JPNM:")), "")
            if grk and jp:
                yield lines[0], set(re.findall(r" (\d+) \{", grk)), jp[6:]


def main():
    data = list(verses())
    out = ["# Freedom Bible (jpnm): key-term renderings across the New Testament", "",
           "Built by scripts/jpnm_key_terms.py from the review tables in data/jpnm-review/. Each line counts the verses",
           "whose Greek has the term and whose jpnm text has the rendering. A rare rendering is listed with its verses;",
           "some are right on purpose (a town assembly is not a church), so each needs a person's judgment.", ""]
    for num, greek, opts in TERMS:
        hits, refs = collections.Counter(), collections.defaultdict(list)
        for ref, nums, jp in data:
            if num in nums:
                for o in opts:
                    text = jp
                    for longer in opts:
                        if longer != o and o in longer:
                            text = text.replace(longer, "")
                    if o in text:
                        hits[o] += 1
                        refs[o].append(ref)
        if not hits:
            continue
        out.append("## %s (G%s)" % (greek, num))
        out.append("")
        top = hits.most_common(1)[0][1]
        for o, n in hits.most_common():
            line = "- %s: %d" % (o, n)
            if n < top and n <= 12:
                books = sorted({r.split()[0] for r in refs[o]})
                line += " (%s)" % ", ".join(refs[o])
                if len(books) == 1 and n > 2:
                    line += ", all in " + books[0]
            out.append(line)
        out.append("")
    OUT.write_text("\n".join(out), encoding="utf-8")
    print("terms", len(TERMS))


if __name__ == "__main__":
    main()
