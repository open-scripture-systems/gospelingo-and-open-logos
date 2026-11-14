"""Prepare per-verse input for the draft word alignment of the 1954 Kougo-yaku New Testament to Greek.

Reads   data/raw/tagnt-*.txt (STEPBible TAGNT, CC BY 4.0) and data/raw/jpn-kougo/jpn-kougo.osis.xml
        (Kougo-yaku 1954/1955, public domain, from seven1m/open-bibles).
Writes  data/kougo-align/input/<BOOK>.jsonl, one verse per line:
        {"ref": "Jhn.1.14", "ja": "<verse text, unaltered, furigana markup removed>",
         "greek": [{"i": 1, "w": "Καὶ", "s": "G2532", "g": "and", "t": "NKO"}, ...]}
        data/kougo-align/batches/<BOOK>-<nn>.txt, the same verses in a compact form for the aligner.

The Japanese text is never changed. Only markup is removed (ruby readings, line and paragraph tags).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "kougo-align"

# TAGNT book code -> OSIS book code used by the Kougo-yaku file
BOOKS = [
    ("Mat", "Matt"), ("Mrk", "Mark"), ("Luk", "Luke"), ("Jhn", "John"), ("Act", "Acts"), ("Rom", "Rom"),
    ("1Co", "1Cor"), ("2Co", "2Cor"), ("Gal", "Gal"), ("Eph", "Eph"), ("Php", "Phil"), ("Col", "Col"),
    ("1Th", "1Thess"), ("2Th", "2Thess"), ("1Ti", "1Tim"), ("2Ti", "2Tim"), ("Tit", "Titus"),
    ("Phm", "Phlm"), ("Heb", "Heb"), ("Jas", "Jas"), ("1Pe", "1Pet"), ("2Pe", "2Pet"), ("1Jn", "1John"),
    ("2Jn", "2John"), ("3Jn", "3John"), ("Jud", "Jude"), ("Rev", "Rev"),
]
OSIS_OF = dict(BOOKS)

LINE = re.compile(r"^([A-Z1-3][A-Za-z]{2})\.(\d+)\.(\d+)(?:[\[{(][^#]*)?#(\d+)=(\S+)$")
BATCH_WORDS = 900  # Greek words per batch file, roughly


def read_greek():
    verses = {}
    order = []
    for name in ("tagnt-mat-jhn.txt", "tagnt-act-rev.txt"):
        for line in (RAW / name).read_text(encoding="utf-8").splitlines():
            cols = line.split("\t")
            m = LINE.match(cols[0]) if cols else None
            if not m or len(cols) < 5:
                continue
            book, ch, vs, _num, typ = m.groups()
            ref = f"{book}.{int(ch)}.{int(vs)}"
            word = re.sub(r"\s*\(.*$", "", cols[1]).strip().strip("[]")
            dstrong = cols[3].split("=")[0].strip()
            gloss = cols[2].strip()
            if ref not in verses:
                verses[ref] = []
                order.append(ref)
            verses[ref].append({"i": len(verses[ref]) + 1, "w": word, "s": dstrong, "g": gloss, "t": typ})
    return verses, order


VERSE_OPEN = re.compile(r'<verse\s+([^>]*?)(/?)>')
ATTR = re.compile(r'(\w+)="([^"]*)"')


def read_kougo():
    xml = (RAW / "jpn-kougo" / "jpn-kougo.osis.xml").read_text(encoding="utf-8")
    out = {}
    joined = {}  # first verse id -> the other ids printed together with it
    pos = 0
    while True:
        m = VERSE_OPEN.search(xml, pos)
        if not m:
            break
        attrs = dict(ATTR.findall(m.group(1)))
        pos = m.end()
        if "eID" in attrs:
            continue
        if "sID" in attrs:
            vid = attrs.get("osisID") or attrs["sID"]
            end = re.compile(r'<verse\s+eID="' + re.escape(attrs["sID"]) + r'"\s*/>').search(xml, pos)
        else:
            vid = attrs.get("osisID")
            end = re.compile(r"</verse>").search(xml, pos)
        if not vid or not end:
            continue
        body = xml[pos:end.start()]
        pos = end.end()
        body = re.sub(r"<title\b.*?</title>", "", body, flags=re.S)
        body = re.sub(r"<note\b.*?</note>", "", body, flags=re.S)
        body = re.sub(r"<[^>]+>", "", body)
        body = re.sub(r"\s+", "", body)
        ids = vid.split()
        out[ids[0]] = out.get(ids[0], "") + body  # a joined verse keeps its text under the first id
        if len(ids) > 1:
            joined[ids[0]] = ids[1:]
    return out, joined


def compact(v):
    lines = [f"## {v['ref']}", f"JA: {v['ja']}"]
    for g in v["greek"]:
        flag = "" if "N" in g["t"] or "n" in g["t"] else " (not in NA)"
        lines.append(f"{g['i']} {g['w']} {g['s']} = {g['g']}{flag}")
    return "\n".join(lines)


def main():
    greek, order = read_greek()
    ja, joined = read_kougo()
    back = {o: t for t, o in BOOKS}
    skip = set()
    for first, rest in joined.items():
        b, ch, vs = first.split(".")
        if b not in back:
            continue
        ref = f"{back[b]}.{ch}.{vs}"
        for other in rest:
            ob, och, ovs = other.split(".")
            oref = f"{back[ob]}.{och}.{ovs}"
            for g in greek.get(oref, []):
                greek[ref].append(dict(g, i=len(greek[ref]) + 1, v=oref))
            skip.add(oref)
            ja[other] = ""
    (OUT / "input").mkdir(parents=True, exist_ok=True)
    (OUT / "batches").mkdir(parents=True, exist_ok=True)
    missing_ja, total, words = [], 0, 0
    used = set()
    manifest = []
    for book, osis in BOOKS:
        rows = []
        for ref in order:
            if not ref.startswith(book + ".") or ref in skip:
                continue
            _, ch, vs = ref.split(".")
            key = f"{osis}.{ch}.{vs}"
            text = ja.get(key, "")
            used.add(key)
            if not text:
                missing_ja.append(ref)
                continue
            rows.append({"ref": ref, "ja": text, "greek": greek[ref]})
        with open(OUT / "input" / f"{book}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        total += len(rows)
        words += sum(len(r["greek"]) for r in rows)
        batch, count, n = [], 0, 1
        for r in rows + [None]:
            if r is None or (count + len(r["greek"]) > BATCH_WORDS and batch):
                name = f"{book}-{n:02d}"
                (OUT / "batches" / f"{name}.txt").write_text(
                    "\n\n".join(compact(b) for b in batch) + "\n", encoding="utf-8")
                manifest.append({"batch": name, "verses": len(batch), "words": count,
                                 "first": batch[0]["ref"], "last": batch[-1]["ref"]})
                batch, count, n = [], 0, n + 1
            if r is not None:
                batch.append(r)
                count += len(r["greek"])
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    nt_osis = {o for _, o in BOOKS}
    extra_ja = sorted(k for k in ja if k.split(".")[0] in nt_osis and k not in used and ja[k])
    print(f"verses with both texts: {total}; Greek words: {words}; batches: {len(manifest)}")
    print(f"Greek verses with no Kougo-yaku text ({len(missing_ja)}): {missing_ja}")
    print(f"Kougo-yaku NT verses with no Greek verse ({len(extra_ja)}): {extra_ja}")


if __name__ == "__main__":
    sys.exit(main())
