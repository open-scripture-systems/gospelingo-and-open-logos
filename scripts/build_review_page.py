"""Build the volunteer review page for the 50-link sample of the draft Kougo-yaku alignment.

    python3 scripts/build_review_page.py        # writes review-page/index.html (not committed)

The page shows one link a screen and asks: right, wrong or not sure. It holds ONLY the links of the sample
sheet (data/kougo-align/review/alignment-review-sample-50.csv), never the whole alignment, and it says at
the top that the links are machine-made and unchecked. Sharing it with a reviewer is the review; it is not a
release of the alignment. The same 50 rows as the sheet are used, in the same order, so a verdict given in
the page is a verdict on that row (scripts/import_review_results.py turns results back into sheet rows).
"""
import csv
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))
import build_workspace as bw  # noqa: E402
from ows.filters import parse_morph  # noqa: E402

SHEET = ROOT / "data" / "kougo-align" / "review" / "alignment-review-sample-50.csv"
TEMPLATE = ROOT / "frontends" / "kougo-volunteer" / "template.html"
OUT = ROOT / "review-page" / "index.html"


def marked_ruby(segs, spans):
    """The verse with furigana kept and the linked run wrapped in <mark>."""
    on = set()
    for a, b in spans:
        on.update(range(a, b))
    out, at = "", 0
    for text, reading in segs:
        hit = any(k in on for k in range(at, at + len(text)))
        if reading:
            piece = f"<ruby>{html.escape(text)}<rt>{html.escape(reading)}</rt></ruby>"
            out += f"<mark>{piece}</mark>" if hit else piece
        else:
            run, was = "", False
            for k, c in enumerate(text):
                now = at + k in on
                if now != was:
                    run += "<mark>" if now else "</mark>"
                    was = now
                run += html.escape(c)
            out += run + ("</mark>" if was else "")
        at += len(text)
    return out.replace("</mark><mark>", "")


def main():
    data = bw.find("raw/tagnt-mat-jhn.txt", "OWS_DATA", bw.HOME_DATA).parent.parent
    align_path = bw.find("kougo-align/kougo-nt-alignment.jsonl", "OWS_DATA", bw.HOME_DATA)
    align = bw.load_alignment(align_path)
    tagnt = bw.read_tagnt_full(data)
    kougo, _ = bw.read_kougo_ruby(data)
    osis = dict(bw.prep.BOOKS)
    names = {code: b for code, b in bw.workspace_books.table()[0].items()}
    items = []
    with open(SHEET, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            ref = row["ref"]
            link = next(l for l in align[ref]["links"]
                        if " ".join(l["s"]) == row["strongs"] and " … ".join(l["ja"]) == row["japanese_linked"])
            where = link.get("in", ref)
            code, ch, vs = where.split(".")
            segs = kougo[f"{osis[code]}.{ch}.{vs}"]
            assert "".join(s[0] for s in segs).replace("　", "") == align[where]["ja"], where
            rows = tagnt[ref]
            words = [r for r in rows if r["i"] in link["g"]]
            b, c, v = ref.split(".")
            items.append({
                "no": int(row["no"]), "ref": f"{names[b]['ja']} {c}:{v}", "ref_en": f"{names[b]['en']} {c}:{v}",
                "ja_ref": "" if where == ref else f"{names[code]['ja']} {ch}:{vs}",
                "greek": [[r["w"].replace("¶", ""), r["i"] in link["g"]] for r in rows if "N" in r["t"] or "n" in r["t"] or r["i"] in link["g"]],
                "words": [{"w": r["w"].strip(".,;·"), "lemma": r["l"], "strong": r["s"], "morph": r["m"],
                           "parse": ", ".join(x for k, x in parse_morph(r["m"]).items() if k != "code" and x),
                           "gloss": r["g"], "lex": r["lg"]} for r in words],
                "ja": "…".join(link["ja"]), "ja_html": marked_ruby(segs, link["spans"]), "en": row["bsb_verse"],
            })
    assert len(items) == 50 and len({x["no"] for x in items}) == 50
    blob = json.dumps(items, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", blob)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print("review page:", OUT, len(page), "bytes,", len(items), "links")


if __name__ == "__main__":
    main()
