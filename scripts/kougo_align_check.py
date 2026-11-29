"""Check draft alignment files and, with --build, write the combined data file.

Usage:
  python3 -I scripts/kougo_align_check.py Jhn-01 [Jhn-02 ...]   check these batches
  python3 -I scripts/kougo_align_check.py --all                 check every batch that has an out file
  python3 -I scripts/kougo_align_check.py --all --build         also write data/kougo-align/kougo-nt-alignment.jsonl
  add --text jpnm to check the Freedom Bible batches in data/jpnm-align (built into jpnm-nt-alignment.jsonl)

A batch passes when every verse of the batch is present once, in order, every Greek number exists and is used
at most once, and every Japanese run is found in the unaltered verse text.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "kougo-align"
BUILT = "kougo-nt-alignment.jsonl"


def load_batch(name):
    verses = []
    cur = None
    for line in (D / "batches" / f"{name}.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            cur = {"ref": line[3:].strip(), "ja": "", "greek": {}}
            verses.append(cur)
        elif line.startswith("JA: "):
            cur["ja"] = line[4:]
        elif line.strip():
            m = re.match(r"^(\d+) (\S+) (\S+) = (.*)$", line)
            if m:
                cur["greek"][int(m.group(1))] = {"w": m.group(2), "s": m.group(3),
                                                  "g": m.group(4).replace(" (not in NA)", "")}
    return verses


def find_nth(text, sub, n):
    pos = -1
    for _ in range(n):
        pos = text.find(sub, pos + 1)
        if pos < 0:
            return -1
    return pos


_BOOK = {}


def book_text(book):
    """ref -> (position, Japanese text) for a whole book, for links that point into a neighbouring verse."""
    if book not in _BOOK:
        rows = [json.loads(l) for l in (D / "input" / f"{book}.jsonl").read_text(encoding="utf-8").splitlines()]
        _BOOK[book] = {r["ref"]: (i, r["ja"]) for i, r in enumerate(rows)}
    return _BOOK[book]


def locate(ja, text):
    """Find a run, or several runs joined by |, each with an optional #n. Returns [(start, end)] or a message."""
    spans = []
    for part in text.split("|"):
        m = re.match(r"^(.+?)(?:#(\d+))?$", part)
        run, nth = m.group(1), int(m.group(2) or 1)
        start = find_nth(ja, run, nth)
        if start < 0:
            count = ja.count(run)
            return f"'{run}'" + (f" #{nth}" if nth > 1 else "") + (
                f" occurs only {count} time(s)" if count else " is not in the JA line")
        spans.append((start, start + len(run)))
    return spans


def check(name):
    errors, rows = [], []
    verses = load_batch(name)
    path = D / "out" / f"{name}.tsv"
    if not path.exists():
        return [f"{name}: no out file"], rows
    lines = [l for l in path.read_text(encoding="utf-8").split("\n") if l.strip()]
    refs = [l.split("\t")[0].strip() for l in lines]
    want = [v["ref"] for v in verses]
    if refs != want:
        missing = [r for r in want if r not in refs]
        extra = [r for r in refs if r not in want]
        dup = sorted({r for r in refs if refs.count(r) > 1})
        errors.append(f"{name}: verse list differs. missing={missing[:10]} extra={extra[:10]} repeated={dup[:10]}"
                      + ("" if missing or extra or dup else " (order differs)"))
    by_ref = {v["ref"]: v for v in verses}
    seen_ref = set()
    for line in lines:
        fields = line.split("\t")
        ref = fields[0].strip()
        v = by_ref.get(ref)
        if not v or ref in seen_ref:
            continue
        seen_ref.add(ref)
        used, links = set(), []
        for f in fields[1:]:
            f = f.strip()
            if not f:
                continue
            m = re.match(r"^(\d+(?:\+\d+)*)=(.+?)(?:@([0-9A-Za-z]+\.\d+\.\d+))?$", f)
            if not m:
                errors.append(f"{ref}: cannot read field '{f}'")
                continue
            nums = [int(x) for x in m.group(1).split("+")]
            text, other = m.group(2), m.group(3)
            bad = [n for n in nums if n not in v["greek"]]
            if bad:
                errors.append(f"{ref}: Greek number {bad} does not exist (verse has 1..{len(v['greek'])})")
                continue
            again = [n for n in nums if n in used]
            if again:
                errors.append(f"{ref}: Greek number {again} is used twice")
                continue
            ja = v["ja"]
            if other and other != ref:
                bt = book_text(ref.split(".")[0])
                if other not in bt or ref not in bt or abs(bt[other][0] - bt[ref][0]) > 2:
                    errors.append(f"{ref}: @{other} must be a verse within two verses of this one")
                    continue
                ja = bt[other][1]
            spans = locate(ja, text)
            if isinstance(spans, str):
                errors.append(f"{ref}: {spans}" + (f" (looked in {other})" if other and other != ref else ""))
                continue
            used.update(nums)
            link = {"g": nums, "s": [v["greek"][n]["s"] for n in nums],
                    "ja": [ja[a:b] for a, b in spans], "spans": [[a, b] for a, b in spans]}
            if other and other != ref:
                link["in"] = other
            links.append(link)
        rows.append({"ref": ref, "ja": v["ja"], "n_greek": len(v["greek"]), "links": links})
    return errors, rows


def main(argv):
    global D, BUILT
    sys.path.insert(0, str(ROOT / "scripts"))
    import kougo_align_prep
    tid, D = kougo_align_prep.text_arg(argv)
    BUILT = kougo_align_prep.ALIGN_TEXTS[tid]["built"]
    _BOOK.clear()
    build = "--build" in argv
    names = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--text")]
    if "--all" in argv:
        names = sorted(p.stem for p in (D / "out").glob("*.tsv"))
    all_rows, bad = [], 0
    for name in names:
        errors, rows = check(name)
        all_rows += rows
        if errors:
            bad += 1
            print(f"{name}: {len(errors)} problem(s)")
            for e in errors[:60]:
                print("  " + e)
        else:
            g = sum(r["n_greek"] for r in rows)
            linked = sum(len(l["g"]) for r in rows for l in r["links"])
            print(f"{name}: OK ({len(rows)} verses, {linked}/{g} Greek words linked)")
    if build:
        manifest = json.loads((D / "manifest.json").read_text(encoding="utf-8"))
        order = {m["batch"]: i for i, m in enumerate(manifest)}
        done = set(names)
        with open(D / BUILT, "w", encoding="utf-8") as f:
            for r in all_rows:
                f.write(json.dumps({k: r[k] for k in ("ref", "ja", "links")}, ensure_ascii=False) + "\n")
        print(f"wrote {len(all_rows)} verses from {len(done)} of {len(order)} batches")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
