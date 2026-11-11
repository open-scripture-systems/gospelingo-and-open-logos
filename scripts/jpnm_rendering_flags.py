#!/usr/bin/env python3
"""Flag inconsistent Freedom Bible (jpnm) renderings of the same Greek word, from the Japanese word study.

Input: frontends/ja-lexicon.json (scripts/export_japanese.py). For each Greek word with a seed glossary entry,
per book, take the verses where exactly one rendering was found in jpnm. If one rendering covers at least
75% of them and another appears at most 3 times, each verse with that other rendering is flagged. A verse
with no rendering found is flagged too when the usual rendering covers at least 90% of all the word's verses
in the book (at least 8 verses): a possible omission, or a reading of a different Greek text.

Only the key terms in KEY are checked, and renderings that are a separate sense of the word (主人 'master'
for κύριος, 聖霊 for πνεῦμα ἅγιον) are left out, so that a flag is about consistency, not about sense.
A not-found verse where the Greek word is in NA28 only is skipped: the Freedom Bible follows the Byzantine text.
These are candidates only, automatic and unchecked; every row is marked check-with-a-native-reader.
A verse that already has a review row citing the same Strong's number is skipped.
Run: python3 -I scripts/jpnm_rendering_flags.py
Writes data/jpnm-review/keyterm-flags/<BOOK>.jsonl and prints each flag.
"""
import json, pathlib, re
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
REV = ROOT / "data" / "jpnm-review"
BOOKS = {"MRK": (1, "Mark"), "JHN": (3, "John")}  # TAGNT book index (Mat=0)
SHARE, RARE, NF_SHARE, NF_MIN = 0.75, 3, 0.90, 8
# Key terms checked (the reviewer brief's list plus εὐθύς), each with renderings that are another sense, not a variant
KEY = {"G2112": (), "G0225": (), "G0227": (), "G0281": ("アーメン",), "G2098": (), "G0266": (), "G4102": (), "G4100": ("任せる",),
       "G3101": (), "G3056": (), "G2222": (), "G0166": (), "G1391": (), "G3140": (), "G3141": (), "G4592": (), "G0026": (),
       "G0025": (), "G5368": ("口づけ",), "G2962": ("主人",), "G1515": (), "G5485": (), "G4151": ("聖霊", "悪霊", "心", "息"),
       "G2316": (), "G5547": ()}


def existing(book):
    """{(ch, vs): set of cited Strong's numbers} from the review rows already drafted."""
    out = {}
    for p in sorted((REV / "findings").glob(book + "-*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                out.setdefault((r["chapter"], r["verse"]), set()).update("G%04d" % int(n) for n in re.findall(r"G0*(\d+)", r["reason"]))
    return out


def flags(d, book):
    bn, name = BOOKS[book]
    vi = d["versions"].index("jpnm")
    have = existing(book)
    out = []
    for sk, w in sorted(d["words"].items()):
        lem, gloss, refs, fl, rings, entry = w
        if not rings or sk not in KEY:
            continue
        labs, idx = rings["jpnm"]
        mine = [(r, i, f) for r, i, f in zip(refs, idx, fl) if r // 1000000 == bn]
        single = Counter(labs[i] for _, i, _ in mine if isinstance(i, int) and i >= 0 and labs[i] not in KEY[sk])
        if not single:
            continue
        usual, n_usual = single.most_common(1)[0]
        n_single = sum(single.values())
        for r, i, f in mine:
            ch, vs = r // 1000 % 1000, r % 1000
            if sk in have.get((ch, vs), set()):
                continue
            text = d["verses"][str(r)][vi]
            kind = None
            if isinstance(i, int) and i >= 0 and labs[i] in KEY[sk]:
                continue
            if isinstance(i, int) and i >= 0 and labs[i] != usual and n_usual / n_single >= SHARE and single[labs[i]] <= RARE:
                kind, here = "minority", labs[i]
            elif i == -1 and f != "n" and text and len(mine) >= NF_MIN and n_usual / len(mine) >= NF_SHARE:
                kind, here = "not-found", None
            if not kind:
                continue
            strings = dict((label, s) for label, s in entry if label)
            current = next((s for s in strings.get(here, []) if s in text), "") if here else ""
            edition = {"b": " The Greek word is in the Byzantine text only here.", "n": " The Greek word is in NA28 only here."}.get(f, "")
            if kind == "minority":
                reason = ("%s (%s) is rendered %s in %d of %d %s verses where the seed glossary finds one rendering; here it is %s.%s"
                          % (lem, sk, usual, n_usual, n_single, name, here, edition))
            else:
                reason = ("%s (%s) is rendered %s in %d of %d %s verses; in this verse none of the glossary renderings (%s) is found.%s"
                          % (lem, sk, usual, n_usual, len(mine), name, " ".join(l for l in labs), edition))
            out.append({"book": book, "chapter": ch, "verse": vs, "category": "key-term", "current": current, "better": "",
                        "reason": reason + " Automatic flag from the Japanese word study, not checked.",
                        "confidence": "check-with-a-native-reader", "auto": True, "flag": kind, "strongs": sk,
                        "usual": usual, "here": here or "", "counts": dict(single), "edition": f})
    return sorted(out, key=lambda r: (r["chapter"], r["verse"], r["strongs"]))


def main():
    d = json.loads((ROOT / "frontends" / "ja-lexicon.json").read_text(encoding="utf-8"))
    dest = REV / "keyterm-flags"
    dest.mkdir(exist_ok=True)
    for book in BOOKS:
        rows = flags(d, book)
        (dest / (book + ".jsonl")).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        print(book, len(rows), "flags")
        for r in rows:
            print("  %d:%d %s %s usual=%s here=%s %s" % (r["chapter"], r["verse"], r["strongs"], r["flag"], r["usual"], r["here"] or "-", r["edition"] or ""))


if __name__ == "__main__":
    main()
