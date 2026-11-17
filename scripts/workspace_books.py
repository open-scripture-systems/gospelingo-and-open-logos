"""The 27 New Testament books as the study workspace names them.

Each row: TAGNT code, OSIS id (also the SBLGNT file stem), English name, the Kougo-yaku (1954) title,
a short Japanese name, and extra names a reader may type in the command box.
aliases() turns a row into every spelling the command box accepts, already normalized.
"""
import re
import unicodedata

BOOKS = [
    ("Mat", "Matt", "Matthew", "マタイによる福音書", "マタイ", ["mt", "matt", "マタイ福音書", "マタイの福音書", "マタ", "マタイ伝", "マタイ伝福音書"]),
    ("Mrk", "Mark", "Mark", "マルコによる福音書", "マルコ", ["mk", "mrk", "mar", "マルコ福音書", "マルコの福音書", "マコ", "マル", "マルコ伝", "マルコ伝福音書"]),
    ("Luk", "Luke", "Luke", "ルカによる福音書", "ルカ", ["lk", "luk", "ルカ福音書", "ルカの福音書", "ルカ伝", "ルカ伝福音書"]),
    ("Jhn", "John", "John", "ヨハネによる福音書", "ヨハネ", ["jn", "jhn", "joh", "ヨハネ福音書", "ヨハネの福音書", "ヨハ", "ヨハネ伝", "ヨハネ伝福音書"]),
    ("Act", "Acts", "Acts", "使徒行伝", "使徒", ["ac", "act", "使徒言行録", "使徒の働き", "使徒行伝", "使徒行録", "使", "行伝", "使徒行傳"]),
    ("Rom", "Rom", "Romans", "ローマ人への手紙", "ローマ", ["ro", "rom", "rm", "ロマ", "ロマ書", "ローマ書", "ローマの信徒への手紙", "ローマ人", "ロマ人への手紙", "ロマ人への書"]),
    ("1Co", "1Cor", "1 Corinthians", "コリント人への第一の手紙", "コリント", ["cor", "co", "コリ"]),
    ("2Co", "2Cor", "2 Corinthians", "コリント人への第二の手紙", "コリント", ["cor", "co", "コリ"]),
    ("Gal", "Gal", "Galatians", "ガラテヤ人への手紙", "ガラテヤ", ["ga", "gal", "ガラテヤ書", "ガラテヤの信徒への手紙", "ガラ", "ガラテヤ人への書"]),
    ("Eph", "Eph", "Ephesians", "エペソ人への手紙", "エペソ", ["ep", "eph", "エフェソ", "エペソ書", "エフェソの信徒への手紙", "エペ", "エフェ", "エペソ人への書"]),
    ("Php", "Phil", "Philippians", "ピリピ人への手紙", "ピリピ", ["php", "phil", "pp", "フィリピ", "ピリピ書", "フィリピの信徒への手紙", "ピリ", "フィリ", "ピリピ人への書"]),
    ("Col", "Col", "Colossians", "コロサイ人への手紙", "コロサイ", ["col", "コロサイ書", "コロサイの信徒への手紙", "コロ", "コロサイ人への書"]),
    ("1Th", "1Thess", "1 Thessalonians", "テサロニケ人への第一の手紙", "テサロニケ", ["thess", "th", "thes", "テサ"]),
    ("2Th", "2Thess", "2 Thessalonians", "テサロニケ人への第二の手紙", "テサロニケ", ["thess", "th", "thes", "テサ"]),
    ("1Ti", "1Tim", "1 Timothy", "テモテへの第一の手紙", "テモテ", ["tim", "ti", "テモ"]),
    ("2Ti", "2Tim", "2 Timothy", "テモテへの第二の手紙", "テモテ", ["tim", "ti", "テモ"]),
    ("Tit", "Titus", "Titus", "テトスへの手紙", "テトス", ["tit", "テトス書", "テト", "テトスへの書"]),
    ("Phm", "Phlm", "Philemon", "ピレモンへの手紙", "ピレモン", ["phm", "phlm", "philem", "フィレモン", "ピレモン書", "ピレ", "フィレ", "ピレモンへの書"]),
    ("Heb", "Heb", "Hebrews", "ヘブル人への手紙", "ヘブル", ["heb", "ヘブライ", "ヘブル書", "ヘブライ人への手紙", "ヘブ", "ヘブル人への書"]),
    ("Jas", "Jas", "James", "ヤコブの手紙", "ヤコブ", ["jas", "jm", "ヤコブ書", "ヤコ", "ヤコブの書"]),
    ("1Pe", "1Pet", "1 Peter", "ペテロの第一の手紙", "ペテロ", ["pet", "pe", "pt", "ペトロ", "ペテ", "ペト"]),
    ("2Pe", "2Pet", "2 Peter", "ペテロの第二の手紙", "ペテロ", ["pet", "pe", "pt", "ペトロ", "ペテ", "ペト"]),
    ("1Jn", "1John", "1 John", "ヨハネの第一の手紙", "ヨハネ", ["john", "jn", "jhn", "jo", "ヨハ"]),
    ("2Jn", "2John", "2 John", "ヨハネの第二の手紙", "ヨハネ", ["john", "jn", "jhn", "jo", "ヨハ"]),
    ("3Jn", "3John", "3 John", "ヨハネの第三の手紙", "ヨハネ", ["john", "jn", "jhn", "jo", "ヨハ"]),
    ("Jud", "Jude", "Jude", "ユダの手紙", "ユダ", ["jud", "jd", "ユダ書", "ユダの書"]),
    ("Rev", "Rev", "Revelation", "ヨハネの黙示録", "黙示録", ["rev", "re", "rv", "apocalypse", "黙示", "ヨハネ黙示録", "黙", "啓示録", "ヨハネの啓示録"]),
]

KANJI = {"1": "一", "2": "二", "3": "三"}
ROMAN = {"1": "i", "2": "ii", "3": "iii"}
ORDINAL = {"1": ("1st", "first"), "2": ("2nd", "second"), "3": ("3rd", "third")}


def key(name):
    """A book name as the command box compares it: NFKC, lower case, no spaces, dots or 'の'."""
    s = unicodedata.normalize("NFKC", name).lower()
    return re.sub(r"[\s.。・の]", "", s)


def aliases(row):
    code, osis, en, ja, ja_short, extra = row
    names = {code, osis, en, ja}
    num = en[0] if en[0] in "123" else ""
    if not num:
        names.update(extra)
        names.add(ja_short)
    else:
        base_en = [en[2:]] + [x for x in extra if x.isascii()]
        base_ja = [ja_short] + [x for x in extra if not x.isascii()]
        for b in base_en:
            for n in (num, ROMAN[num]) + ORDINAL[num]:
                names.add(n + b)
        for b in base_ja:
            for n in (num, KANJI[num], "第" + num, "第" + KANJI[num]):
                names.update([n + b, b + n, n + b + "書", b + "書" + n])
            names.add(ROMAN[num].upper() + b)
            if num in "12":     # the 文語訳 titles: コリント前書, テサロニケ後書
                names.add(b + ("前書" if num == "1" else "後書"))
        # the names of the 新共同訳 family, typed often: コリントの信徒への手紙一, ヨハネの手紙一, ペトロの手紙一
        tail = ja.split("第")[0]
        names.add(tail + "手紙" + KANJI[num])
        names.add(tail + "手紙" + num)
        for mid in ("の信徒への手紙", "への手紙", "の手紙"):
            names.add(ja_short + mid + KANJI[num])
    return sorted({key(n) for n in names if n})


def table():
    """code -> {osis, en, ja, short, order}; plus alias -> code. A clash between two books is an error."""
    books, alias = {}, {}
    for n, row in enumerate(BOOKS):
        code, osis, en, ja, ja_short, _ = row
        short = ja_short if en[0] not in "123" else ja_short + KANJI[en[0]]
        books[code] = {"osis": osis, "en": en, "ja": ja, "short": short, "order": n}
        for a in aliases(row):
            if alias.get(a, code) != code:
                raise ValueError(f"book name {a!r} means both {alias[a]} and {code}")
            alias[a] = code
    return books, alias


if __name__ == "__main__":
    b, a = table()
    print(len(b), "books,", len(a), "names")
