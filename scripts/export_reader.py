"""Export the Interlinear Reader: one small JSON file per chapter, English first, from the Berean tables (public domain).

Each file: {"p": [parsings], "h": {verse: section heading}, "v": [[verse, [[english, original, transliteration, parse index, key]]]]}.
key is the Word Study entry for the word, or null when there is none. Words with no English of their own are left out.
"""
import json, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows.build import BOOKS, BSB_NAMES, RAW, strong_key  # noqa: E402
from ows.hebrew import BSB_OT, OT  # noqa: E402

OUT = os.path.join(ROOT, 'frontends', 'reader', 'data')
NAME_TO_CODE = dict(zip(BSB_OT + BSB_NAMES, OT + BOOKS))
DISPLAY = {'Psalm': 'Psalms', 'Song of Solomon': 'Song of Solomon'}
NO_ENGLISH = ('', '-', '. . .', 'vvv')
REFTEXT = re.compile(r'<span class=\|reftext\|>.*?</span>')
TAG = re.compile(r'<[^>]*>')


def clean(s):
    return re.sub(r'\s+', ' ', TAG.sub('', REFTEXT.sub('', s))).strip()


def english(p):
    """The word as printed: opening quote, word, punctuation; the tables' editorial brackets are dropped, as in the verse text."""
    word = clean(p[18]).replace('[', '').replace(']', '').replace('{', '').replace('}', '').strip()
    return ''.join((clean(p[17]), word, clean(p[19]), clean(p[20]))).strip()


def hebrew_keys():
    """Strong's number -> the most used Hebrew Word Study entry for it."""
    with open(os.path.join(ROOT, 'frontends', 'hlexicon.json'), encoding='utf8') as f:
        lem = json.load(f)['lemmas']
    best = {}
    for k, e in lem.items():
        n = len(e[2].split('.')) if isinstance(e[2], str) else len(e[2])
        base = re.match(r'H\d+', k).group(0)
        if n > best.get(base, ('', -1))[1]:
            best[base] = (k, n)
    return {b: v[0] for b, v in best.items()}


def main():
    with open(os.path.join(ROOT, 'frontends', 'lexicon.json'), encoding='utf8') as f:
        greek = set(json.load(f)['lemmas'])
    heb = hebrew_keys()
    chapters = defaultdict(lambda: {'verses': defaultdict(list), 'heads': {}})
    order, langs = [], {}
    book = None
    ch = vs = 0
    with open(os.path.join(RAW, 'bsb.tsv'), encoding='utf8') as f:
        f.readline()
        for line in f:
            p = line.rstrip('\n').split('\t')
            p += [''] * (23 - len(p))
            if p[12]:
                m = re.match(r'(.+) (\d+):(\d+)$', p[12].strip())
                if m:
                    book, ch, vs = m.group(1), int(m.group(2)), int(m.group(3))
                    if book not in order:
                        order.append(book)
                    if p[13] and clean(p[13]):
                        chapters[(book, ch)]['heads'][vs] = clean(p[13])
            if not book or p[4] not in ('Greek', 'Hebrew', 'Aramaic') or not p[2].strip().isdigit():
                continue
            if clean(p[18]) in NO_ENGLISH:
                continue
            greek_word = p[4] == 'Greek'
            langs[book] = 'el' if greek_word else 'he'
            num = (p[11] if greek_word else p[10]).strip()
            key = None
            if num.isdigit():
                if greek_word:
                    k = strong_key('G' + num)
                    key = k if k in greek else None
                else:
                    key = heb.get('H%04d' % int(num))
            chapters[(book, ch)]['verses'][vs].append((int(p[2]), english(p), p[5].strip(), p[7].strip(), p[9].strip(), key))
    os.makedirs(OUT, exist_ok=True)
    count, total = 0, 0
    index = []
    for book in order:
        code, n = NAME_TO_CODE[book], 0
        for (b, c), data in sorted((k, v) for k, v in chapters.items() if k[0] == book):
            parses, seen, verses = [], {}, []
            for v in sorted(data['verses']):
                rows = []
                for _, eng, orig, tr, parse, key in sorted(data['verses'][v]):
                    if parse not in seen:
                        seen[parse] = len(parses)
                        parses.append(parse)
                    rows.append([eng, orig, tr, seen[parse], key])
                verses.append([v, rows])
            path = os.path.join(OUT, '%s.%d.json' % (code, c))
            with open(path, 'w', encoding='utf8') as f:
                json.dump({'p': parses, 'h': data['heads'], 'v': verses}, f, ensure_ascii=False, separators=(',', ':'))
            count += 1
            total += os.path.getsize(path)
            n = max(n, c)
        index.append({'c': code, 'n': DISPLAY.get(book, book), 'ch': n, 'lang': langs[book]})
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))
    print('reader: %d books, %d chapters, %.1f MB' % (len(index), count, total / 1e6))


if __name__ == '__main__':
    main()
