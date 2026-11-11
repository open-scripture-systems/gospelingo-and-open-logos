#!/usr/bin/env python3
"""Export the Japanese word study data (Mark and John) to frontends/ja-lexicon.json.

Per Strong's number (STEPBible TAGNT, NA28 words plus Byzantine-only words): every verse in these books where
the word occurs, and per Japanese Bible the rendering found in that verse by the seed glossary
(src/ows/japanese.py explains the method). Verse texts are stored once and shared by all words.

Run: python3 -I scripts/export_japanese.py
Shape:
  {"books": [...], "versions": ["jpnm", "kougo"(, "bungo")], "vnames": {...},
   "verses": {"<ref int>": ["jpnm text", "kougo text", ...]},
   "words": {"G2112": [lemma, gloss, [refs], edition flags "" or "b"/"n" per ref,
                        {version: [[labels], [per-ref label index | -1 not found | [indexes] several found]]} or null,
                        [[label or null for blockers, [strings]]] (the seed glossary entry) or null]}}
"""
import json, os, sqlite3, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows import japanese as J
from ows.build import BOOKS as ALL_BOOKS

DB = os.path.join(ROOT, 'data', 'ows.sqlite')
OUT = os.path.join(ROOT, 'frontends', 'ja-lexicon.json')


def occurrences(con, books):
    """{skey: {ref: edition flag}}; flag '' both texts, 'n' NA28 only, 'b' Byzantine only."""
    seen = defaultdict(lambda: defaultdict(set))
    info = defaultdict(Counter)
    q = 'SELECT skey, bookno, ch, vs, editions, lemma, lex_gloss FROM %s WHERE book IN (%s)' % ('%s', ','.join('?' * len(books)))
    for table in ('word', 'variant_word'):
        for sk, bn, ch, vs, ed, lem, gl in con.execute(q % table, books):
            ref = bn * 1000000 + ch * 1000 + vs
            ed = ed or ''
            if table == 'word':
                seen[sk][ref].add('both' if 'Byz' in ed else 'na')
            elif 'Byz' in ed and 'NA28' not in ed:
                seen[sk][ref].add('byz')
            if table == 'word':
                info[sk][(lem, gl)] += 1
    out = {}
    for sk, refs in seen.items():
        out[sk] = {r: ('' if 'both' in s or ('na' in s and 'byz' in s) else 'n' if 'na' in s else 'b') for r, s in refs.items()}
    return out, info


def build():
    con = sqlite3.connect(DB)
    books = list(J.BOOKS)
    occ, info = occurrences(con, books)
    texts = {}  # ref -> {version: text}
    for b in books:
        bn = ALL_BOOKS.index(b)
        for v, verses in J.load_texts(b).items():
            for (ch, vs), t in verses.items():
                texts.setdefault(bn * 1000000 + ch * 1000 + vs, {})[v] = t
    versions = [v for v in J.VERSIONS if any(v in t for t in texts.values())]
    gloss = J.read_glossary()
    words, used = {}, set()
    for sk in sorted(occ):
        refs = sorted(occ[sk])
        if sk not in info:  # Byzantine-only lemma: take its lemma from variant_word
            r = con.execute('SELECT lemma, lex_gloss FROM variant_word WHERE skey=? LIMIT 1', (sk,)).fetchone()
            info[sk][(r[0], r[1])] += 1
        (lem, gl), _ = info[sk].most_common(1)[0]
        flags = ''.join(occ[sk][r] or '.' for r in refs)
        rings = None
        if sk in gloss:
            labs, rings = J.labels(gloss[sk]), {}
            for v in versions:
                idx = []
                for r in refs:
                    t = texts.get(r, {}).get(v)
                    f = J.find(t, gloss[sk]) if t else []
                    found = [labs.index(x[0]) for x in f]
                    idx.append(found[0] if len(found) == 1 else found if found else -1)
                rings[v] = [labs, idx]
        entry = [[label, strings] for label, strings in gloss[sk]] if sk in gloss else None
        words[sk] = [lem, gl, refs, flags, rings, entry]
        used.update(refs)
    verses = {str(r): [texts.get(r, {}).get(v, '') for v in versions] for r in sorted(used)}
    vnames = {v: list(J.VERSIONS[v]) for v in versions}
    return {'books': ALL_BOOKS, 'versions': versions, 'vnames': vnames, 'verses': verses, 'words': words,
            'method': 'seed glossary, literal match in the verse text; automatic and unchecked'}


def main():
    d = build()
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    seeded = [k for k, w in d['words'].items() if w[4]]
    print(len(d['words']), 'words,', len(seeded), 'with a seed glossary,', len(d['verses']), 'verses,',
          'versions', d['versions'], os.path.getsize(OUT), 'bytes')


if __name__ == '__main__':
    main()
