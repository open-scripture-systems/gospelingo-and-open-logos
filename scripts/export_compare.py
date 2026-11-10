"""Export Compare Translations: one JSON file per New Testament chapter.

Each file: {"v": [[verse, BSB text, ULT text, UST text, [[greek, key, BSB, ULT, UST, differs]]]]}.
key is the Word Study entry or null; differs is 1 when the translations that aligned the word use different English.
"""
import json, os, re, sqlite3, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows.build import BOOKS, BSB_NAMES, RAW  # noqa: E402

OUT = os.path.join(ROOT, 'frontends', 'compare', 'data')
DB = os.path.join(ROOT, 'data', 'ows.sqlite')
PUNCT = re.compile(r'[.,;:·!?\u0387\u037e\u2019\u2018\u201c\u201d()\[\]]+')


def usfm_verses(path):
    """Plain verse text from an aligned USFM file: {(chapter, verse): text}."""
    with open(path, encoding='utf8') as f:
        raw = f.read()
    raw = re.sub(r'\\f\b.*?\\f\*', '', raw, flags=re.S)
    raw = re.sub(r'\\zaln-s\s*\|[^\\]*\\\*', '', raw)
    raw = raw.replace('\\zaln-e\\*', '')
    raw = re.sub(r'\\w ([^|\\]*)\|[^\\]*\\w\*', r'\1', raw)
    out = {}
    for ch in re.split(r'\\c (?=\d)', raw)[1:]:
        c = int(re.match(r'\d+', ch).group(0))
        for m in re.finditer(r'\\v (\d+)(?:-(\d+))?\s*(.*?)(?=\\v \d|\Z)', ch, flags=re.S):
            text = re.sub(r'\\[a-z]+\d*\*?', ' ', m.group(3))
            text = re.sub(r'\s+', ' ', text).strip()
            text = re.sub(r'\s+([,.;:!?\u2019\u201d)])', r'\1', text)
            text = re.sub(r'([\u2018\u201c(])\s+', r'\1', text)
            out[(c, int(m.group(1)))] = text
    return out


def main():
    with open(os.path.join(ROOT, 'frontends', 'lexicon.json'), encoding='utf8') as f:
        lex = set(json.load(f)['lemmas'])
    con = sqlite3.connect(DB)
    os.makedirs(OUT, exist_ok=True)
    names = dict(zip(BOOKS, BSB_NAMES))
    index, count, total = [], 0, 0
    files = {'ULT': {}, 'UST': {}}
    for ver in files:
        d = os.path.join(RAW, ver.lower())
        for fn in sorted(os.listdir(d)):
            m = re.match(r'\d+-([1-3A-Z]{3})\.usfm$', fn)
            if m:
                files[ver][m.group(1).title()] = usfm_verses(os.path.join(d, fn))
    for book in BOOKS:
        ult, ust = files['ULT'].get(book), files['UST'].get(book)
        if ult is None or ust is None:
            raise SystemExit('missing USFM for %s' % book)
        rows = defaultdict(lambda: defaultdict(list))
        for wid, c, v, gk, key, ver, eng, norm in con.execute(
                'SELECT w.id, w.ch, w.vs, w.greek, w.skey, r.version, r.english, r.norm FROM word w '
                'JOIN rendering r ON r.word_id = w.id WHERE w.book = ? AND r.version IN ("BSB", "ULT", "UST") ORDER BY w.ch, w.vs, w.wn', (book,)):
            r = rows[(c, v)][wid]
            if not r:
                r.extend([PUNCT.sub('', gk).strip(), key if key in lex else None, {}, {}])
            r[2][ver] = eng
            r[3][ver] = norm
        verses = defaultdict(dict)
        for c, v, text in con.execute('SELECT ch, vs, text FROM verse_text WHERE book = ? ORDER BY ch, vs', (book,)):
            verses[c][v] = text
        for c in sorted(verses):
            out = []
            for v in sorted(verses[c]):
                words = []
                for wid in sorted(rows.get((c, v), {})):
                    gk, key, eng, norm = rows[(c, v)][wid]
                    differs = 1 if len({n for n in norm.values() if n}) > 1 else 0
                    words.append([gk, key, eng.get('BSB', ''), eng.get('ULT', ''), eng.get('UST', ''), differs])
                out.append([v, verses[c][v], ult.get((c, v), ''), ust.get((c, v), ''), words])
            path = os.path.join(OUT, '%s.%d.json' % (book, c))
            with open(path, 'w', encoding='utf8') as f:
                json.dump({'v': out}, f, ensure_ascii=False, separators=(',', ':'))
            count += 1
            total += os.path.getsize(path)
        index.append({'c': book, 'n': names[book], 'ch': max(verses)})
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))
    print('compare: %d books, %d chapters, %.1f MB' % (len(index), count, total / 1e6))


if __name__ == '__main__':
    main()
