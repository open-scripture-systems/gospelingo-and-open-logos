"""Draw the 200-link random sample of the draft 口語訳 alignment for the published error rate.

    python3 scripts/draw_review_sample.py     # writes data/kougo-align/review/alignment-review-sample-200.csv

The sheet holds 200 links a reader is shown, in four parts of 50, with the same columns as the 50-link sheet plus
part and kind. How it is drawn, and why the earlier random rows are kept, is in scripts/review_samples.py. The seed is
fixed, so the same data gives the same sheet. An existing sheet is never written over: a person may be part way
through it. Nothing here is committed or published; the sheet and the pages built from it stay on this machine until
Kentaro says to share them.
"""
import csv
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))
import build_workspace as bw  # noqa: E402
import review_samples as rs  # noqa: E402

COLUMNS = ["no", "ref", "sample", "part", "kind", "greek_words", "lemma", "strongs", "english_gloss",
           "japanese_linked", "kougo_verse_with_link_marked", "greek_verse", "bsb_verse",
           "verdict (ok / wrong / unsure)", "correct_japanese_if_wrong", "reviewer_note", "reviewer_name", "date"]


def bsb_verses():
    """TAGNT-style ref -> BSB verse text for the 27 New Testament books."""
    path = Path(os.environ["OWS_BSB"]) if os.environ.get("OWS_BSB") else bw.HOME_BSB
    books, _ = bw.workspace_books.table()
    src = json.loads(path.read_text(encoding="utf-8"))["books"]
    out = {}
    for n, code in enumerate(books):
        for ch in src[39 + n]["chapters"]:
            for v in ch["verses"]:
                if v["text"].strip():
                    out[f"{code}.{ch['chapter']}.{v['verse']}"] = v["text"].strip()
    return out


def main():
    if rs.SHEET200.exists():
        sys.exit(f"{rs.SHEET200} exists (kept as it is; delete it to draw a new one)")
    align_path = bw.find("kougo-align/kougo-nt-alignment.jsonl", "OWS_DATA", bw.HOME_DATA)
    data = bw.find("raw/tagnt-mat-jhn.txt", "OWS_DATA", bw.HOME_DATA).parent.parent
    align = bw.load_alignment(align_path)
    flags = json.loads((align_path.parent / "flags.json").read_text(encoding="utf-8"))
    queue = {(x[0], x[1]) for rows in flags.values() if isinstance(rows, list) for x in rows
             if isinstance(x, list) and len(x) >= 2}
    tagnt = bw.read_tagnt_full(data)
    bsb = bsb_verses()
    pool = rs.population(align, queue, bw.ARTICLE, bw.PARTICLE_ONLY)
    kept = {(r["ref"], r["strongs"], r["japanese_linked"]): int(r["no"]) for r in rs.read(rs.SHEET50) if r["sample"] == "random"}
    pick = rs.draw(pool, kept)
    assert len(pick) == rs.SIZE and len({rs.key(r, l) for r, l, _ in pick}) == rs.SIZE
    kinds = Counter()
    rs.REVIEW.mkdir(parents=True, exist_ok=True)
    with open(rs.SHEET200, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLUMNS)
        for at, (ref, link, no) in enumerate(pick):
            rows = {r["i"]: r for r in tagnt.get(ref, [])}
            words = [rows[i] for i in link["g"] if i in rows]
            ja = align[link.get("in", ref)]["ja"]   # a link into a neighbouring verse has its spans in that verse
            marked, pos = "", 0
            for a, b in sorted(link["spans"]):
                marked += ja[pos:a] + "【" + ja[a:b] + "】"
                pos = b
            marked += ja[pos:]
            k = rs.kind(words)
            kinds[k] += 1
            w.writerow([no, ref, "random-200" if no >= rs.FIRST_NEW else "random-200 (kept from the 50 sheet)",
                        rs.part_of(at), k,
                        " ".join(x["w"] for x in words), " ".join(x["l"] for x in words), " ".join(link["s"]),
                        " / ".join(x["g"] for x in words), " … ".join(link["ja"]), marked,
                        " ".join(r["w"].replace("¶", "") for r in tagnt.get(ref, [])), bsb.get(ref, ""),
                        "", "", "", "", ""])
    old = sum(1 for _, _, n in pick if n < rs.FIRST_NEW)
    print(f"{rs.SHEET200}: {len(pick)} links from {len(pool)} a reader is shown; {old} kept from the 50 sheet;"
          f" kinds {dict(kinds)}")


if __name__ == "__main__":
    main()
