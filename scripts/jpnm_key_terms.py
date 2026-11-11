#!/usr/bin/env python3
"""List verses where a key Greek term appears but the usual jpnm rendering does not.
Run: python3 -I scripts/jpnm_key_terms.py MRK
"""
import re, sys, pathlib
REV = pathlib.Path(__file__).resolve().parent.parent / "data" / "jpnm-review"
# (label, Strong's numbers that must all be in the verse, accepted Japanese renderings)
TERMS = [("kingdom of God", ["932", "2316"], ["神の国", "神の王国", "神の御国"]),
         ("Son of Man", ["5207", "444"], ["人の子"]),
         ("kyrios", ["2962"], ["主"]),
         ("aletheia", ["225"], ["真理", "真実", "まこと", "本当"]),
         ("agape/agapao", ["25"], ["愛"]), ("agape", ["26"], ["愛"]), ("phileo", ["5368"], ["愛", "好", "口づけ", "接吻"]),
         ("euangelion", ["2098"], ["福音"]), ("hamartia", ["266"], ["罪"]),
         ("pisteuo", ["4100"], ["信じ", "信頼", "任せ", "信用"]), ("pistis", ["4102"], ["信仰", "信頼"]),
         ("mathetes", ["3101"], ["弟子"]), ("basileia", ["932"], ["国", "王国", "御国", "王権", "王位"]),
         ("pneuma", ["4151"], ["霊"]), ("soterizo", ["4982"], ["救", "癒", "治", "いや", "助"]),
         ("zoe aionios", ["2222", "166"], ["永遠のいのち", "永遠の命"]), ("logos", ["3056"], ["言葉", "ことば", "言", "話", "こと", "勘定", "理由", "うわさ"])]
for book in sys.argv[1:] or ["MRK"]:
    for p in sorted(REV.glob(book + "-*.md")):
        ref = g = None
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "): ref = line[3:]
            elif line.startswith("GRK: "): g = set(re.findall(r" (\d+) \{", line))
            elif line.startswith("JPNM: "):
                for label, nums, ok in TERMS:
                    if all(n in g for n in nums) and not any(o in line for o in ok):
                        print(ref, "|", label, "|", line[6:])
