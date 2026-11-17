"""Build the shared data layer for the study workspace (frontends/workspace).

One build merges, per chapter:
  SBLGNT text            data/sources/sblgnt/<Book>.txt (CC BY 4.0, Faithlife/SBLGNT)
  STEPBible TAGNT        data/raw/tagnt-*.txt (CC BY 4.0): lemma, Strong's, morphology, gloss
  Kougo-yaku 1954/1955   data/raw/jpn-kougo/jpn-kougo.osis.xml (public domain in Japan), furigana kept
  Berean Standard Bible  BSB.json (public domain), read from the chapter-and-verse project
and, in separate files that the page loads only when the reader switches the flag on:
  the draft Kougo-yaku alignment and Strong's concordance (data/kougo-align), machine made, not reviewed.

Writes  frontends/workspace/data/manifest.json          sources, licences, books, counts
        frontends/workspace/data/<Book>/<n>.json        one chapter, every text
        frontends/workspace/data/<Book>/<n>.align.json  UNVERIFIED alignment links for that chapter
        frontends/workspace/data/lex.json               every Strong's number in the built books
        frontends/workspace/data/lex.align.json         UNVERIFIED Kougo-yaku renderings per Strong's number
        data/kougo-align/review/alignment-review-sample-50.csv   review sheet for a person (--review-sheet)

Nothing is downloaded. Raw data is looked for in this checkout first, then in the paths named by
OWS_DATA (a data/ folder) and OWS_BSB (BSB.json). The output folder is not committed.
"""
import csv
import difflib
import json
import os
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))
import kougo_align_prep as prep  # noqa: E402  (reuse the TAGNT reader and the book table)
from ows.filters import parse_morph  # noqa: E402

OUT = ROOT / "frontends" / "workspace" / "data"
HOME_DATA = Path.home() / "coding" / "open-word-study" / "data"
HOME_BSB = Path.home() / "coding" / "chapter-and-verse" / "sources" / "BSB.json"

# TAGNT code, SBLGNT file stem, BSB book name, English name, Japanese name (Kougo-yaku title)
BUILD_BOOKS = [("Jhn", "John", "John", "John", "ヨハネによる福音書")]

# Texts that must never enter this build. The check runs over every source row in the manifest.
NOT_FREE = ("NET", "新改訳", "Shinkaiyaku", "Rahlfs", "ESV", "NIV")

SOURCES = [
    {"id": "sblgnt", "name": "SBL Greek New Testament (SBLGNT) v1.2", "used": "Greek text as read",
     "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
     "url": "https://github.com/Faithlife/SBLGNT",
     "credit": "Copyright 2010 by the Society of Biblical Literature and Logos Bible Software",
     "changes": "Split into words; each word matched to its STEPBible TAGNT row."},
    {"id": "tagnt", "name": "STEPBible TAGNT (Translators Amalgamated Greek NT)",
     "used": "Lemma, Strong's number, morphology and gloss for each Greek word",
     "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
     "url": "https://github.com/STEPBible/STEPBible-Data",
     "credit": "STEP Bible, Tyndale House Cambridge, STEPBible.org",
     "changes": "Rows reduced to the fields shown; words counted per Strong's number."},
    {"id": "kougo", "name": "口語訳聖書 (Kougo-yaku), New Testament 1954", "used": "Japanese text with furigana",
     "license": "Public domain in Japan since 2006-01-01 (US status not checked)", "license_url": "",
     "url": "https://github.com/seven1m/open-bibles",
     "credit": "日本聖書協会 1954/1955 text, digitized in seven1m/open-bibles (jpn-kougo.osis.xml)",
     "changes": "None to the wording. Furigana kept as ruby."},
    {"id": "bsb", "name": "Berean Standard Bible (BSB)", "used": "English text",
     "license": "Public domain since 2023-04-30", "license_url": "https://berean.bible/terms.htm",
     "url": "https://github.com/scrollmapper/bible_databases",
     "credit": "The Holy Bible, Berean Standard Bible, BSB. Dedicated to the public domain.",
     "changes": "None."},
    {"id": "kougo-align", "name": "Kougo-yaku to Greek word alignment and Strong's concordance (DRAFT)",
     "used": "Off by default. Japanese rendering of each Greek word, shown only behind the unverified flag",
     "license": "Not released. Machine draft that no person has checked. Do not publish.", "license_url": "",
     "url": "", "credit": "open-word-study draft, built on TAGNT and the 1954 Kougo-yaku",
     "changes": "", "unverified": True},
    {"id": "dockview", "name": "dockview-core 8.9.0", "used": "Tiles, tabs and saved layouts (code, not data)",
     "license": "MIT", "license_url": "https://github.com/mathuo/dockview/blob/master/LICENSE",
     "url": "https://github.com/mathuo/dockview", "credit": "Copyright (c) 2021 mathuo", "changes": "None."},
]


def find(rel, env, fallback):
    for base in (ROOT / "data", Path(os.environ[env]) if os.environ.get(env) else None, fallback):
        if base and (base / rel).exists():
            return base / rel
    return None


def norm(word):
    """Greek word reduced to bare lower-case letters so editions can be compared."""
    s = unicodedata.normalize("NFD", word)
    s = "".join(c for c in s if unicodedata.category(c).startswith("L")).lower()
    return s.replace("ς", "σ")


def read_tagnt_full(data):
    """ref -> list of word rows in file order (the alignment's word numbers are positions in this list)."""
    verses = {}
    for name in ("tagnt-mat-jhn.txt", "tagnt-act-rev.txt"):
        for line in (data / "raw" / name).read_text(encoding="utf-8").splitlines():
            cols = line.split("\t")
            m = prep.LINE.match(cols[0]) if cols else None
            if not m or len(cols) < 6:
                continue
            book, ch, vs, _num, typ = m.groups()
            ref = f"{book}.{int(ch)}.{int(vs)}"
            word = re.sub(r"\s*\(.*$", "", cols[1]).strip().strip("[]")
            strong, _, morph = cols[3].partition("=")
            lemma, _, lgloss = cols[4].partition("=")
            rows = verses.setdefault(ref, [])
            rows.append({"i": len(rows) + 1, "w": word, "s": strong.strip(), "m": morph.strip(),
                         "l": lemma.strip(), "lg": lgloss.strip(), "g": cols[2].strip(),
                         "sbl": "SBL" in cols[5].split("+"), "t": typ})
    return verses


RUBY = re.compile(r'<w\b[^>]*\bgloss="([^"]*)"[^>]*>(.*?)</w>', re.S)


def read_kougo_ruby(data):
    """OSIS id -> [[text, reading or ""], ...]. Same verse walk as kougo_align_prep.read_kougo, ruby kept."""
    xml = (data / "raw" / "jpn-kougo" / "jpn-kougo.osis.xml").read_text(encoding="utf-8")
    out = {}
    pos = 0
    while True:
        m = prep.VERSE_OPEN.search(xml, pos)
        if not m:
            break
        attrs = dict(prep.ATTR.findall(m.group(1)))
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
        segs = []
        at = 0
        for r in RUBY.finditer(body):
            segs.append([body[at:r.start()], ""])
            segs.append([r.group(2), r.group(1)])
            at = r.end()
        segs.append([body[at:], ""])
        clean = []
        for text, reading in segs:
            text = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", text))
            if text:
                clean.append([text, reading])
        key = vid.split()[0]
        out[key] = out.get(key, []) + clean
    return out


def read_sblgnt(stem):
    path = ROOT / "data" / "sources" / "sblgnt" / f"{stem}.txt"
    verses = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\S.*? (\d+):(\d+)\t(.*)$", line)
        if m:
            verses[(int(m.group(1)), int(m.group(2)))] = m.group(3).strip()
    return verses


def match_sblgnt(tokens, rows):
    """For each SBLGNT token, the TAGNT word number it corresponds to, or None."""
    a = [norm(t) for t in tokens]
    cand = [r for r in rows if r["sbl"]] or rows
    b = [norm(r["w"]) for r in cand]
    hit = [None] * len(tokens)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                hit[i1 + k] = cand[j1 + k]["i"]
    return hit


def load_alignment(path):
    if not path or not path.exists():
        return {}
    return {json.loads(l)["ref"]: json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l}


def review_sheet(align_dir, tagnt, align, bsb_text):
    """50 links for a person to check: 35 drawn from all links, 15 from the article and particle queue."""
    rng = random.Random(20261117)
    flags = json.loads((align_dir / "flags.json").read_text(encoding="utf-8"))
    queue = {(r, j) for rows in flags.values() if isinstance(rows, list) for r, j in
             (x[:2] for x in rows if isinstance(x, list) and len(x) >= 2)}
    pool, queued = [], []
    for ref in sorted(align):
        for link in align[ref]["links"]:
            item = (ref, link)
            (queued if (ref, "…".join(link["ja"])) in queue else pool).append(item)
    pick = rng.sample(pool, 35) + rng.sample(queued, min(15, len(queued)))
    if len(pick) < 50:
        pick += rng.sample(pool, 50 - len(pick))
    data_out = ROOT / "data" / "kougo-align" / "review"
    data_out.mkdir(parents=True, exist_ok=True)
    path = data_out / "alignment-review-sample-50.csv"
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["no", "ref", "sample", "greek_words", "lemma", "strongs", "english_gloss",
                    "japanese_linked", "kougo_verse_with_link_marked", "greek_verse", "bsb_verse",
                    "verdict (ok / wrong / unsure)", "correct_japanese_if_wrong", "reviewer_note",
                    "reviewer_name", "date"])
        for n, (ref, link) in enumerate(pick, 1):
            rows = {r["i"]: r for r in tagnt.get(ref, [])}
            words = [rows[i] for i in link["g"] if i in rows]
            ja = align[ref]["ja"]
            marked, at = "", 0
            for a, b in sorted(link["spans"]):
                marked += ja[at:a] + "【" + ja[a:b] + "】"
                at = b
            marked += ja[at:]
            w.writerow([n, ref, "queue (article or particle)" if n > 35 else "random",
                        " ".join(x["w"] for x in words), " ".join(x["l"] for x in words),
                        " ".join(link["s"]), " / ".join(x["g"] for x in words), " … ".join(link["ja"]),
                        marked, " ".join(r["w"].replace("¶", "") for r in tagnt.get(ref, [])), bsb_text.get(ref, ""),
                        "", "", "", "", ""])
    return path


def main():
    tag_dir = find("raw/tagnt-mat-jhn.txt", "OWS_DATA", HOME_DATA)
    if not tag_dir:
        sys.exit("TAGNT not found. Run scripts/fetch_data.sh or set OWS_DATA to a data/ folder.")
    data = tag_dir.parent.parent
    bsb_path = Path(os.environ.get("OWS_BSB", "")) if os.environ.get("OWS_BSB") else HOME_BSB
    tagnt = read_tagnt_full(data)
    kougo = read_kougo_ruby(data)
    # The draft alignment is looked for on its own: it lives only where the alignment lane left it.
    align_path = find("kougo-align/kougo-nt-alignment.jsonl", "OWS_DATA", HOME_DATA)
    align_dir = align_path.parent if align_path else None
    align = load_alignment(align_path)
    conc_path = align_dir / "concordance" / "by-strongs.json" if align_dir else None
    conc = json.loads(conc_path.read_text(encoding="utf-8")) if conc_path and conc_path.exists() else {}

    nt_count = Counter(r["s"] for rows in tagnt.values() for r in rows if "N" in r["t"] or "n" in r["t"])
    lex, lex_align = {}, {}
    books_meta = {}
    stats = {"sblgnt_tokens": 0, "sblgnt_matched": 0, "ja_mismatch": 0, "links": 0, "verses": 0}
    bsb_text = {}
    bsb_books = json.loads(bsb_path.read_text(encoding="utf-8"))["books"]
    for n, (code, _osis) in enumerate(prep.BOOKS):  # the 27 NT books follow the 39 OT books, same order
        for ch in bsb_books[39 + n]["chapters"]:
            for v in ch["verses"]:
                bsb_text[f"{code}.{ch['chapter']}.{v['verse']}"] = v["text"]

    for code, stem, bsb_name, en_name, ja_name in BUILD_BOOKS:
        sbl = read_sblgnt(stem)
        osis = prep.OSIS_OF[code]
        chapters = sorted({c for c, _ in sbl})
        books_meta[code] = {"en": en_name, "ja": ja_name, "chapters": len(chapters), "verses": {}}
        book_refs = defaultdict(list)
        (OUT / code).mkdir(parents=True, exist_ok=True)
        for ch in chapters:
            verses, links_out = [], {}
            for (c, v) in sorted(k for k in sbl if k[0] == ch):
                ref = f"{code}.{c}.{v}"
                rows = tagnt.get(ref, [])
                tokens = sbl[(c, v)].split()
                hit = match_sblgnt(tokens, rows)
                stats["sblgnt_tokens"] += len(tokens)
                stats["sblgnt_matched"] += sum(1 for h in hit if h)
                by_i = {r["i"]: r for r in rows}
                words = []
                for tok, h in zip(tokens, hit):
                    r = by_i.get(h)
                    if not r:
                        words.append({"t": tok})
                        continue
                    words.append({"t": tok, "i": r["i"], "s": r["s"], "m": r["m"], "g": r["g"]})
                    book_refs[r["s"]].append(f"{c}:{v}")
                    if r["s"] not in lex:
                        lex[r["s"]] = {"l": r["l"], "g": r["lg"], "nt": nt_count[r["s"]], "forms": {}}
                    lex[r["s"]]["forms"].setdefault(r["m"], parse_morph(r["m"]))
                ja = kougo.get(f"{osis}.{c}.{v}", [])
                en = bsb_text.get(ref, "")
                verses.append({"v": v, "gr": words, "ja": ja, "en": en})
                a = align.get(ref)
                if a:
                    if a["ja"] != "".join(s[0] for s in ja):
                        stats["ja_mismatch"] += 1
                    else:
                        links_out[str(v)] = [{"g": l["g"], "s": l["s"], "sp": l["spans"]} for l in a["links"]]
                        stats["links"] += len(a["links"])
                stats["verses"] += 1
            books_meta[code]["verses"][str(ch)] = len(verses)
            (OUT / code / f"{ch}.json").write_text(
                json.dumps({"book": code, "chapter": ch, "verses": verses}, ensure_ascii=False), encoding="utf-8")
            (OUT / code / f"{ch}.align.json").write_text(json.dumps(
                {"status": "unverified", "note": "Machine draft. No person has checked these links.",
                 "verses": links_out}, ensure_ascii=False), encoding="utf-8")
        for s, refs in book_refs.items():
            lex[s].setdefault("refs", {})[code] = refs
    for s in lex:
        lex[s]["forms"] = sorted(
            ({"code": k, **{x: y for x, y in v.items() if x != "code"}} for k, v in lex[s]["forms"].items()),
            key=lambda f: f["code"])
        c = conc.get(s)
        if c:
            lex_align[s] = {"total": c["total"], "linked": c["linked"],
                            "r": [{"ja": r["ja"], "n": r["n"], "refs": r["refs"][:8]} for r in c["renderings"][:25]]}
    (OUT / "lex.json").write_text(json.dumps(lex, ensure_ascii=False), encoding="utf-8")
    (OUT / "lex.align.json").write_text(json.dumps(
        {"status": "unverified", "note": "Machine draft. No person has checked these renderings.",
         "strongs": lex_align}, ensure_ascii=False), encoding="utf-8")
    for src in SOURCES:
        blob = json.dumps(src, ensure_ascii=False)
        assert not any(bad in blob for bad in NOT_FREE), f"not-free text named in sources: {src['id']}"
    manifest = {"books": books_meta, "sources": SOURCES, "stats": stats,
                "alignment": {"status": "unverified", "present": bool(align), "default": "off"}}
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(stats))
    if "--review-sheet" in sys.argv and align:
        print("review sheet:", review_sheet(align_dir, tagnt, align, bsb_text))


if __name__ == "__main__":
    main()
