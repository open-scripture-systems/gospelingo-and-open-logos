#!/usr/bin/env python3
"""List the Freedom Bible review rows that need a Japanese reader's judgment.

These rows (confidence check-with-a-native-reader) are about Japanese wording where the Byzantine and
critical texts agree, so the Greek alone cannot settle them. Writes research/freedom-bible-native-reader-rows.md,
one numbered item per row with the verse, the jpnm text, the draft wording and the reason, and an empty
line for the reader's answer.
Run: python3 -I scripts/jpnm_native_reader.py
"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jpnm_books import BOOKS  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIND = ROOT / "data" / "jpnm-review" / "findings"
OUT = ROOT / "research" / "freedom-bible-native-reader-rows.md"


def main():
    order = list(BOOKS)
    rows = []
    for f in FIND.glob("*.jsonl"):
        for line in open(f, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                if not r.get("drop") and r["confidence"] == "check-with-a-native-reader":
                    rows.append(r)
    rows.sort(key=lambda r: (order.index(r["book"]), r["chapter"], r["verse"]))
    out = ["# Freedom Bible (jpnm): rows for a Japanese reader", "",
           "Built by scripts/jpnm_native_reader.py. Each row is about Japanese wording where the Byzantine and",
           "critical Greek texts agree, so the Greek cannot decide it. For each one, mark keep (the current jpnm",
           "text stays), change (the draft is better) or other (write your own wording).", "",
           "%d rows." % len(rows), ""]
    for i, r in enumerate(rows, 1):
        out += ["## %d. %s %d:%d (%s)" % (i, r["book"], r["chapter"], r["verse"], r["category"]), "",
                "- Current: %s" % r["current"],
                "- Draft: %s" % r["better"],
                "- Why: %s" % r["reason"],
                "- Answer (keep / change / other): ", ""]
    OUT.write_text("\n".join(out), encoding="utf-8")
    print("rows", len(rows))


if __name__ == "__main__":
    main()
