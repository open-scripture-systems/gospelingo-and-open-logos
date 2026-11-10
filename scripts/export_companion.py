"""Export every New Testament chapter for the Passage Companion, one file per chapter, from the same
passage.guide() the presets use (8 cross references per verse, as in the presets)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows import api, passage  # noqa: E402
from ows.build import BOOKS, BSB_NAMES  # noqa: E402
from ows.hebrew import OT  # noqa: E402

OUT = os.path.join(ROOT, 'frontends', 'passage', 'data')


def main():
    con = api.connect()
    os.makedirs(OUT, exist_ok=True)
    index, count, total = [], 0, 0
    # Old Testament first, in Bible order: text and 5 cross references per verse
    for code, osis in zip(OT, passage.OSIS[:39]):
        chapters = [r[0] for r in con.execute('SELECT DISTINCT ch FROM bsb WHERE book = ? ORDER BY ch', (osis,))]
        for c in chapters:
            g = passage.ot_chapter(con, osis, c, xref_limit=5)
            g['range'] = '%s.%d' % (code, c)
            path = os.path.join(OUT, '%s.%d.json' % (code, c))
            with open(path, 'w', encoding='utf8') as f:
                json.dump(g, f, ensure_ascii=False, separators=(',', ':'))
            count += 1
            total += os.path.getsize(path)
        index.append({'c': code, 'n': passage.NICE[osis], 'ch': max(chapters), 'ot': 1})
        print(code, end=' ', flush=True)
    for book, name in zip(BOOKS, BSB_NAMES):
        chapters = [r[0] for r in con.execute('SELECT DISTINCT ch FROM word WHERE book = ? ORDER BY ch', (book,))]
        for c in chapters:
            last = con.execute('SELECT MAX(vs) FROM word WHERE book = ? AND ch = ?', (book, c)).fetchone()[0]
            g = passage.guide(con, '%s.%d.1-%d.%d' % (book, c, c, last), xref_limit=8)
            g['range'], g['title'] = '%s.%d' % (book, c), '%s %d' % (name, c)
            path = os.path.join(OUT, '%s.%d.json' % (book, c))
            with open(path, 'w', encoding='utf8') as f:
                json.dump(g, f, ensure_ascii=False, separators=(',', ':'))
            count += 1
            total += os.path.getsize(path)
        index.append({'c': book, 'n': name, 'ch': max(chapters)})
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))
    print('companion: %d books, %d chapters, %.1f MB' % (len(index), count, total / 1e6))


if __name__ == '__main__':
    main()
