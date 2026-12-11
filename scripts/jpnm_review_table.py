#!/usr/bin/env python3
"""Build per-chapter review tables for the Japanese Freedom Bible (jpnm).

Each verse: Robinson-Pierpont Byzantine Greek (word, Strong's, parsing),
the jpnm text with its footnotes, the 1955 Kougo-yaku as a cross-check, and the
World English Bible (eBible's own English, which follows the Byzantine Majority Text).
Run with: python3 -I scripts/jpnm_review_table.py MRK   (or JHN, or any NT book code in scripts/jpnm_books.py)
Inputs live in data/raw (see scripts/fetch_data.sh); output goes to data/jpnm-review/.
"""
import csv, re, sys, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jpnm_books import BOOKS  # noqa: E402  (all 27 NT books)


def jpnm(path):
    out, notes, ch, v = {}, {}, 0, None
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        m = re.match(r"\\c (\d+)", line)
        if m:
            ch, v = int(m.group(1)), None
            continue
        m = re.match(r"\\v (\d+)\s*(.*)", line)
        if m:
            v = int(m.group(1)); line = m.group(2); out[(ch, v)] = ""
        elif v is None or re.match(r"\\(id|ide|h|toc\d|mt\d|s\d?|r|ms\d?|mr|sp|d|cl|cp)\b", line):  # headings, speaker labels, psalm titles
            continue
        for f in re.findall(r"\\f \+ (.*?)\\f\*", line):
            f = re.sub(r"\\fr [\d:\-, ]+", "", f)
            notes.setdefault((ch, v), []).append(re.sub(r"\\\+?\w+\*?\s?", "", f).strip())
        line = re.sub(r"\\f \+ .*?\\f\*\s?", "", line)
        line = re.sub(r"\\x \+ .*?\\x\*\s?", "", line)
        line = re.sub(r"\\\+?\w+\*?\s?", "", line)
        out[(ch, v)] += line.strip()
    return out, notes


def kougo(path, name):
    t = path.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r'<verse (?:sID="[^"]+" )?osisID="%s\.(\d+)\.(\d+)"\s*(/?)>' % name, t):
        end = t.find("</verse>" if not m.group(3) else "<verse eID", m.end())
        s = re.sub(r"<title.*?</title>", "", t[m.end():end], flags=re.S)
        out[(int(m.group(1)), int(m.group(2)))] = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))
    return out


def web(path, code):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"%s (\d+):(\d+) (.*)" % code, line)
        if m: out[(int(m.group(1)), int(m.group(2)))] = m.group(3).strip()
    return out


def greek(path):
    out = {}
    with path.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out[(int(r["chapter"]), int(r["verse"]))] = r["text"].strip()
    return out


def main(book):
    b = BOOKS[book]
    j, notes = jpnm(RAW / "jpnm" / "usfm" / b["usfm"])
    k = kougo(RAW / "jpn-kougo" / "jpn-kougo.osis.xml", b["osis"])
    g = greek(RAW / "byz-rp" / b["rp"])
    w = web(RAW / "engwebp" / "vpl" / "engwebp_vpl.txt", b["web"])
    dest = ROOT / "data" / "jpnm-review"; dest.mkdir(exist_ok=True)
    keys = sorted(set(j) | set(g))
    for ch in sorted({c for c, _ in keys}):
        lines = ["# %s %d: Byzantine Greek (RP), jpnm, Kougo 1955" % (book, ch), ""]
        for c, v in keys:
            if c != ch: continue
            lines += ["## %s %d:%d" % (book, c, v), "GRK: " + g.get((c, v), "(not in RP at this number)"),
                      "JPNM: " + j.get((c, v), "(MISSING in jpnm)")]
            for n in notes.get((c, v), []): lines.append("JPNM-NOTE: " + n)
            lines += ["KOUGO: " + k.get((c, v), "(none)"), "WEB: " + w.get((c, v), "(none)"), ""]
        (dest / ("%s-%02d.md" % (book, ch))).write_text("\n".join(lines), encoding="utf-8")
    print(book, "verses jpnm", len(j), "rp", len(g), "kougo", len(k),
          "only-jpnm", sorted(set(j) - set(g))[:10], "only-rp", sorted(set(g) - set(j))[:10])


if __name__ == "__main__":
    for b in sys.argv[1:] or ["MRK", "JHN"]:
        main(b)
