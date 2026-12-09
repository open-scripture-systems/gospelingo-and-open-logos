#!/usr/bin/env python3
"""Write research/freedom-bible-suggestions-index.md: one line per NT book with row counts and a link.

Reads data/jpnm-review/findings/*.jsonl (rows marked "drop" are counted apart) and the book list in
scripts/jpnm_books.py. Run: python3 -I scripts/jpnm_review_index.py
"""
import collections, glob, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jpnm_books

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIND = ROOT / "data" / "jpnm-review" / "findings"
OUT = ROOT / "research" / "freedom-bible-suggestions-index.md"
LEVELS = ("high", "medium", "check-with-a-native-reader")


def counts(code):
    c, chapters = collections.Counter(), 0
    for f in sorted(glob.glob(str(FIND / ("%s-*.jsonl" % code)))):
        chapters += 1
        for line in open(f, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                c["dropped" if r.get("drop") else r["confidence"]] += 1
    return c, chapters


def main():
    rows, total = [], collections.Counter()
    for code, b in jpnm_books.BOOKS.items():
        c, chapters = counts(code)
        if not chapters:
            continue
        total.update(c)
        n = sum(c[k] for k in LEVELS)
        rows.append("| [%s](freedom-bible-suggestions-%s.md) | %d | %d | %d | %d | %d | %d |" % (
            b["en"], b["slug"], chapters, n, c["high"], c["medium"], c["check-with-a-native-reader"], c["dropped"]))
    n = sum(total[k] for k in LEVELS)
    text = [
        "# Freedom Bible (jpnm) suggestions: all books",
        "",
        "**AI helped draft every row. Each row needs a person to check it against the Greek before anything is sent to eBible.org.**",
        "",
        "How the review works: [freedom-bible-review-howto.md](freedom-bible-review-howto.md). Master text: Robinson-Pierpont 2018 (Byzantine).",
        "Rows marked check-with-a-native-reader are about Japanese wording where the Greek texts agree; a native reader should look at those first.",
        "Dropped rows stay in the findings files with a reason and are not shown on the book pages.",
        "",
        "Total: %d rows (high %d, medium %d, check-with-a-native-reader %d), %d dropped." % (
            n, total["high"], total["medium"], total["check-with-a-native-reader"], total["dropped"]),
        "",
        "| Book | Chapters | Rows | High | Medium | Native reader | Dropped |",
        "|---|---|---|---|---|---|---|",
    ] + rows + [""]
    OUT.write_text("\n".join(text), encoding="utf-8")
    print("books", len(rows), "rows", n)


if __name__ == "__main__":
    main()
