"""Turn results from the volunteer review page into review sheet rows the build reads.

    python3 scripts/import_review_results.py result.txt [more.txt ...]   # the text a reviewer sent back
    python3 scripts/import_review_results.py exported/reviews/*.json     # documents read from the page's store

A result text starts with a line  OWS-REVIEW|1|name|mode|date  followed by  number|verdict|correct|note  lines.
Each reviewer gets one file, data/kougo-align/review/verdicts-<n>.csv (not committed), written again in full
each time. scripts/build_workspace.py reads these files: a verdict counts for a link's review state only with
a name on it and only from the Greek mode. Answers from the "English meaning" mode are kept in the file and
counted in the build's message, but do not mark a link as checked.
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / "data" / "kougo-align" / "review"
SHEET = REVIEW / "alignment-review-sample-50.csv"
COLUMNS = ["no", "ref", "strongs", "japanese_linked", "verdict (ok / wrong / unsure)", "correct_japanese_if_wrong",
           "reviewer_note", "reviewer_name", "date", "mode"]


def parse(path):
    """-> (name, mode, date, {number: (verdict, correct, note)})"""
    text = path.read_text(encoding="utf-8")
    if text.lstrip().startswith("{"):
        d = json.loads(text)
        d = d.get("data", d)
        return (d.get("name", ""), d.get("mode", ""), (d.get("updated") or "")[:10],
                {int(no): (a.get("v", ""), a.get("fix", ""), a.get("note", "")) for no, a in d.get("v", {}).items()})
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    start = next(i for i, l in enumerate(lines) if l.startswith("OWS-REVIEW|"))
    _, _version, name, mode, date = lines[start].split("|")[:5]
    answers = {}
    for line in lines[start + 1:]:
        parts = (line.split("|") + ["", "", ""])[:4]
        if parts[0].isdigit():
            answers[int(parts[0])] = (parts[1], parts[2], parts[3])
    return name, mode, date, answers


def main():
    with open(SHEET, encoding="utf-8-sig", newline="") as f:
        sheet = {int(r["no"]): r for r in csv.DictReader(f)}
    for arg in sys.argv[1:]:
        name, mode, date, answers = parse(Path(arg))
        if not name.strip() or mode not in ("greek", "gloss"):
            print(arg, "skipped: no reviewer name or unknown mode")
            continue
        out = REVIEW / ("verdicts-" + hashlib.sha1((name + "|" + mode).encode()).hexdigest()[:10] + ".csv")
        with open(out, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(COLUMNS)
            for no in sorted(answers):
                verdict, fix, note = answers[no]
                if no in sheet and verdict in ("ok", "wrong", "unsure"):
                    r = sheet[no]
                    w.writerow([no, r["ref"], r["strongs"], r["japanese_linked"], verdict, fix, note, name.strip(), date, mode])
        print(arg, "->", out.name, len(answers), "answers,", mode)


if __name__ == "__main__":
    main()
