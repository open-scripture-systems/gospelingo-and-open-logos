"""Export every New Testament chapter for the Passage Workbench, one compact file per chapter, from the same
guide.guide() the presets use. Words are arrays (see WORD) and parsings are stored once per file."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows import api, guide  # noqa: E402
from ows.build import BOOKS, BSB_NAMES  # noqa: E402

OUT = os.path.join(ROOT, 'frontends', 'guide', 'data')
WORD = ('greek', 'translit', 'lemma', 'strongs', 'gloss', 'lex_gloss', 'morph', 'nt_count', 'book_count', 'passage_count',
        'rare', 'BSB', 'ULT', 'UST', 'not_in', 'instead', 'spelling')


def pack(g):
    morphs, seen, verses = [], {}, []
    for v in g['verses']:
        words = []
        for w in v['words']:
            key = json.dumps(w['morph'], sort_keys=True)
            if key not in seen:
                seen[key] = len(morphs)
                morphs.append(w['morph'])
            r = w['renderings']
            words.append([w['greek'].replace('¶', '').strip(), w['translit'], w['lemma'], w['strongs'], w['gloss'], w['lex_gloss'],
                          seen[key], w['nt_count'], w['book_count'], w['passage_count'], 1 if w['rare'] else 0,
                          r.get('BSB') or '', r.get('ULT') or '', r.get('UST') or '', w['not_in'], w['instead'], w['spelling']])
        verses.append([v['ref'], words])
    return {'m': morphs, 'v': verses, 'rare': g['rare'], 'repeated': g['repeated'], 'textual_notes': g['textual_notes'],
            'editions': g['editions'], 'words': g['words']}


def main():
    con = api.connect()
    os.makedirs(OUT, exist_ok=True)
    index, count, total = [], 0, 0
    for book, name in zip(BOOKS, BSB_NAMES):
        chapters = [r[0] for r in con.execute('SELECT DISTINCT ch FROM word WHERE book = ? ORDER BY ch', (book,))]
        for c in chapters:
            last = con.execute('SELECT MAX(vs) FROM word WHERE book = ? AND ch = ?', (book, c)).fetchone()[0]
            g = guide.guide(con, '%s.%d.1-%d.%d' % (book, c, c, last))
            path = os.path.join(OUT, '%s.%d.json' % (book, c))
            with open(path, 'w', encoding='utf8') as f:
                json.dump(pack(g), f, ensure_ascii=False, separators=(',', ':'))
            count += 1
            total += os.path.getsize(path)
        index.append({'c': book, 'n': name, 'ch': max(chapters)})
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))
    print('workbench: %d books, %d chapters, %.1f MB' % (len(index), count, total / 1e6))


if __name__ == '__main__':
    main()
