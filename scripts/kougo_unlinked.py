#!/usr/bin/env python3
"""Greek words with no Japanese link in the draft 口語訳 alignment, by part of speech, and a seeded sample of the
content words among them (nouns, verbs, adjectives, adverbs) for a person to read.

A random sample of links (scripts/review_samples.py) measures wrong links; it never sees a link that is missing.
This lists the other side: Greek content words the draft left unlinked. Guideline 10 of
research/kougo-alignment-guidelines.md prefers a missing link to a wrong one, so most of these are right to be
unlinked; the sample shows how many are not.

Reads data/kougo-align/batches (Greek words, gitignored, see README) and data/kougo-align/out (links), and the part
of speech from the STEPBible TAGNT morphology in data/ows.sqlite (table word), its Strong's numbers lined up with difflib.

Usage: python3 -I scripts/kougo_unlinked.py [--sample N] [--seed S]
"""
import argparse
import collections
import difflib
import random
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kougo_align_check as K  # noqa: E402

CONTENT = ("N", "V", "A", "ADV")


def morphs(con, ref, greek):
    """Part of speech for each Greek word, by lining up the verse's Strong's numbers with the TAGNT rows.

    difflib (standard library) finds the longest common runs, so a Byzantine word with no row in the table (the
    table holds the NA28 words only) is skipped without pulling the next words onto a later row of the same number.
    """
    book, ch, vs = ref.split(".")
    rows = con.execute("select strongs, morph from word where book=? and ch=? and vs=? order by wn",
                       (book, int(ch), int(vs))).fetchall()
    ns = sorted(greek)
    a = [greek[n]["s"][:5] for n in ns]
    b = [r[0][:5] for r in rows]
    out = {}
    for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(m.size):
            out[ns[m.a + k]] = rows[m.b + k][1]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=60)
    ap.add_argument("--seed", type=int, default=20261209)
    a = ap.parse_args()
    con = sqlite3.connect(ROOT / "data" / "ows.sqlite")
    total, unlinked, content = collections.Counter(), collections.Counter(), []
    for f in sorted((ROOT / "data" / "kougo-align" / "out").glob("*.tsv")):
        verses = {v["ref"]: v for v in K.load_batch(f.stem)}
        for line in f.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            v = verses.get(parts[0])
            if not v:
                continue
            linked = {int(x) for p in parts[1:] for x in re.split(r"[+,]", p.split("=")[0]) if x.isdigit()}
            ms = morphs(con, parts[0], v["greek"])
            for n, g in v["greek"].items():
                pos = ms.get(n, "?").split("-")[0]
                total[pos] += 1
                if n not in linked:
                    unlinked[pos] += 1
                    if pos in CONTENT:
                        content.append((parts[0], n, g["w"], g["g"], ms[n], v["ja"]))
    print(f"Greek words {sum(total.values())}, unlinked {sum(unlinked.values())}")
    for pos in sorted(total, key=lambda p: -total[p]):
        if total[pos] >= 100:
            print(f"  {pos:5} {unlinked[pos]:6} of {total[pos]:6} unlinked ({100 * unlinked[pos] / total[pos]:.1f}%)")
    print(f"Content words unlinked: {len(content)} of {sum(total[p] for p in CONTENT)}")
    random.seed(a.seed)
    for i, (ref, n, w, gloss, m, ja) in enumerate(random.sample(content, min(a.sample, len(content))), 1):
        print(f"{i}\t{ref}\t{n}\t{w}\t{m}\t{gloss}\t{ja}")


if __name__ == "__main__":
    main()
