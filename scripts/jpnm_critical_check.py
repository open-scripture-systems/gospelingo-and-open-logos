#!/usr/bin/env python3
"""Check every Freedom Bible review row (not dropped, not a native-reader wording row) that says jpnm "follows the critical text".

For each such row, compare the NA28 words of that verse (from STEPBible TAGNT, CC BY 4.0, edition tags per
word) with the Byzantine RP 2018 words. If NA28 and RP read the same, the row's reason names the wrong
source (the reading then comes from another edition such as Westcott-Hort or SBL), so it is listed.
Inputs (not in git): data/raw/tagnt-mat-jhn.txt, data/raw/tagnt-act-rev.txt, data/raw/byz-rp/*.csv.
Run: python3 -I scripts/jpnm_critical_check.py   (exit 1 if any row is listed)
"""
import collections, csv, json, pathlib, re, sys, unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jpnm_books

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
FIND = ROOT / "data" / "jpnm-review" / "findings"
TAGNT_BOOK = {"Mat": "MAT", "Mrk": "MRK", "Luk": "LUK", "Jhn": "JHN", "Act": "ACT", "Rom": "ROM", "1Co": "1CO",
              "2Co": "2CO", "Gal": "GAL", "Eph": "EPH", "Php": "PHP", "Col": "COL", "1Th": "1TH", "2Th": "2TH",
              "1Ti": "1TI", "2Ti": "2TI", "Tit": "TIT", "Phm": "PHM", "Heb": "HEB", "Jas": "JAS", "1Pe": "1PE",
              "2Pe": "2PE", "1Jn": "1JN", "2Jn": "2JN", "3Jn": "3JN", "Jud": "JUD", "Rev": "REV"}


def norm(word):
    word = unicodedata.normalize("NFD", word)
    return "".join(c for c in word if unicodedata.category(c)[0] == "L").lower().replace("ς", "σ")


def na28_words():
    words, moved = collections.defaultdict(list), set()
    for name in ("tagnt-mat-jhn.txt", "tagnt-act-rev.txt"):
        for line in open(RAW / name, encoding="utf-8"):
            m = re.match(r"([1-3]?[A-Z][a-z]{1,2})\.(\d+)\.(\d+)#\d+", line)
            cols = line.split("\t")
            if not m or m.group(1) not in TAGNT_BOOK or len(cols) < 6:
                continue
            key = (TAGNT_BOOK[m.group(1)], int(m.group(2)), int(m.group(3)))
            if re.search(r"(^|\+)NA28(\+|$|»)", cols[5]):
                words[key].append(norm(cols[1].split(" (")[0]))
                if "NA28»" in cols[5]:
                    moved.add(key)
    return words, moved


def rp_words():
    out = {}
    for usfm, b in jpnm_books.BOOKS.items():
        for row in csv.reader(open(RAW / "byz-rp" / b["rp"], encoding="utf-8")):
            if row[0] != "chapter":
                out[(usfm, int(row[0]), int(row[1]))] = [norm(w) for w in row[2].split()
                                                         if not w[0].isdigit() and not w.startswith("{")]
    return out


def main():
    na, moved = na28_words()
    rp = rp_words()
    checked, listed = 0, []
    for f in sorted(FIND.glob("*.jsonl")):
        for line in open(f, encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("drop") or r["confidence"] == "check-with-a-native-reader" or "critical" not in r["reason"].lower():
                continue
            key = (r["book"], r["chapter"], r["verse"])
            if key not in na or key not in rp:
                continue
            checked += 1
            if na[key] == rp[key] and key not in moved:
                listed.append("%s %d:%d  %s" % (key[0], key[1], key[2], r["current"]))
    print("rows checked:", checked, "| NA28 reads like RP:", len(listed))
    for item in listed:
        print("  " + item)
    return 1 if listed else 0


if __name__ == "__main__":
    sys.exit(main())
