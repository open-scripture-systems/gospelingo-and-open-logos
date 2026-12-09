#!/usr/bin/env python3
"""Merge reviewed findings (data/jpnm-review/findings/*.jsonl) into
research/freedom-bible-suggestions-<book>.md in eBible's suggestion format.
Checks that every "current" reading is an exact substring of the jpnm verse.
Run: python3 -I scripts/jpnm_suggestions.py MRK
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REV = ROOT / "data" / "jpnm-review"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jpnm_books import BOOKS  # noqa: E402
NAMES = {k: (v["en"], v["slug"]) for k, v in BOOKS.items()}
ORDER = {"high": 0, "medium": 1, "check-with-a-native-reader": 2}


def verses(book):
    out = {}
    for p in sorted(REV.glob(book + "-*.md")):
        key = None
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"## \w+ (\d+):(\d+)", line)
            if m: key = (int(m.group(1)), int(m.group(2)))
            elif line.startswith("JPNM: ") and key: out[key] = line[6:]
            elif line.startswith("JPNM-NOTE: ") and key: out[key] += "\n" + line[11:]
    return out


def main(book):
    name, slug = NAMES[book]
    text = verses(book)
    rows, bad = [], []
    for p in sorted((REV / "findings").glob(book + "-*.jsonl")):
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip(): continue
            r = json.loads(line)
            if r.get("drop"): continue
            v = text.get((r["chapter"], r["verse"]), "").replace(" ", "")
            r["current"] = r["current"].replace(" ", "")
            if r["current"] not in v or r["current"] == r["better"] or r["confidence"] not in ORDER:
                bad.append("%s line %d (%s %d:%d)" % (p.name, n, book, r["chapter"], r["verse"]))
                continue
            rows.append(r)
    rows.sort(key=lambda r: (r["chapter"], r["verse"], ORDER[r["confidence"]]))
    chapters = sorted({r["chapter"] for r in rows})
    out = ["# Freedom Bible (jpnm) suggestions: %s" % name, "",
           "**AI helped draft every row below. Each row needs a person to check it against the Greek before anything is sent to eBible.org.**", "",
           "- Translation under review: jpnm (Japanese Freedom Bible, public domain, ebible.org/jpnm, source files dated 2026-11-25).",
           "- Master text: Greek Byzantine text (Robinson-Pierpont 2018, public domain). Numbers like G2112 are Strong's numbers.",
           "- Cross-check only: 口語訳 1955.",
           "- Format per row is the one eBible's editor asked for: translation, book, chapter, verse, current reading, better reading. A one-line reason and a confidence follow.",
           "- Confidence: high, medium, or check-with-a-native-reader.",
           "- Scope: only omissions, additions, mistranslations, names and numbers, key-term consistency, and typos. No style preferences.",
           "- Per-verse tables used for the review: `data/jpnm-review/`. Built by `scripts/jpnm_review_table.py`; this file by `scripts/jpnm_suggestions.py`.", "",
           "Rows: %d (high %d, medium %d, check-with-a-native-reader %d). Chapters covered: %s." % (
               len(rows), *(sum(r["confidence"] == c for r in rows) for c in ORDER),
               ", ".join(map(str, chapters)) or "none"), ""]
    esc = lambda s: s.replace("|", "\\|").replace("\n", " ")
    for ch in chapters:
        out += ["## %s %d" % (name, ch), "",
                "| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |",
                "|---|---|---|---|---|---|---|---|"]
        for r in rows:
            if r["chapter"] == ch:
                out.append("| jpnm | %s | %d | %d | %s | %s | %s | %s |" % (
                    name, ch, r["verse"], esc(r["current"]), esc(r["better"] + ("; or, %s: %s" % (r["alt_when"], r["alt"]) if r.get("alt") else "")), esc(r["reason"]), r["confidence"]))
        out.append("")
    s = "\n".join(out)
    assert "\u2014" not in s and "\u2013" not in s, "dash found"
    (ROOT / "research" / ("freedom-bible-suggestions-%s.md" % slug)).write_text(s, encoding="utf-8")
    print(book, "rows", len(rows), "rejected", bad)


if __name__ == "__main__":
    for b in sys.argv[1:] or ["MRK"]:
        main(b)
