"""Export every New Testament chapter for the Grammar Lens, one small file per chapter, with the same word
shape as export_passages.py. Parsings are stored once per file: {"m": [parsing], "v": [[ref, [[greek, translit,
gloss, BSB, strongs, lemma, parsing index]]]]}."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows import api, filters  # noqa: E402
from ows.build import BOOKS, BSB_NAMES  # noqa: E402

OUT = os.path.join(ROOT, 'frontends', 'highlight', 'data')
KEYS = ('pos', 'tense', 'voice', 'mood', 'person', 'case', 'number', 'gender', 'code')


def main():
    con = api.connect()
    os.makedirs(OUT, exist_ok=True)
    index, count, total = [], 0, 0
    for book, name in zip(BOOKS, BSB_NAMES):
        chapters = [r[0] for r in con.execute('SELECT DISTINCT ch FROM word WHERE book = ? ORDER BY ch', (book,))]
        for c in chapters:
            last = con.execute('SELECT MAX(vs) FROM word WHERE book = ? AND ch = ?', (book, c)).fetchone()[0]
            p = filters.passage(con, '%s.%d.1-%d.%d' % (book, c, c, last), [], ('BSB',))
            morphs, seen, verses = [], {}, []
            for v in p['verses']:
                words = []
                for w in v['words']:
                    m = {k: w['morph'][k] for k in KEYS if k in w['morph']}
                    key = json.dumps(m, sort_keys=True)
                    if key not in seen:
                        seen[key] = len(morphs)
                        morphs.append(m)
                    words.append([w['greek'].replace('¶', '').strip(), w['translit'], w['gloss'], w['renderings']['BSB'] or '',
                                  w['morph']['strongs'], w['morph']['lemma'], seen[key]])
                verses.append([v['ref'], words])
            path = os.path.join(OUT, '%s.%d.json' % (book, c))
            with open(path, 'w', encoding='utf8') as f:
                json.dump({'m': morphs, 'v': verses}, f, ensure_ascii=False, separators=(',', ':'))
            count += 1
            total += os.path.getsize(path)
        index.append({'c': book, 'n': name, 'ch': max(chapters)})
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))
    print('lens: %d books, %d chapters, %.1f MB' % (len(index), count, total / 1e6))


if __name__ == '__main__':
    main()
