"""Hebrew and Aramaic pronunciation letters for the Interlinear Reader.

The Berean tables print a letter for every vowel point as written: qamets is always a long a and every shewa is
sounded, so the word for "in my ears" in Ezekiel 9:1 reads with four syllables where it is said with three
(bə·ʾoz·nay: qamets hatuf, silent shewa), and aleph and ayin get two quote marks that look alike. This module asks
the open-source hebrew-transliteration library (Charles Loder, MIT, SBL academic style,
https://github.com/charlesLoder/hebrew-transliteration) for the letters instead.

    cd scripts/translit && npm install --ignore-scripts      once; the version is pinned in package.json

The answers are kept in data/raw/translit/hebrew-letters.json, so only new words are sent to the library.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(ROOT, 'data', 'raw', 'translit', 'hebrew-letters.json')
with open(os.path.join(HERE, 'package.json'), encoding='utf8') as _f:
    VERSION = json.load(_f)['dependencies']['hebrew-transliteration']
BATCH = 4000


def ready():
    return os.path.isdir(os.path.join(HERE, 'node_modules', 'hebrew-transliteration'))


def plain(parse):
    """True for a Qal perfect: its qamets is long and the shewa after it is sounded (ʾā·kə·lâ, "she ate"), where the
    library's word list would read the same letters as a noun with qamets hatuf (ʾok·lâ, "food")."""
    return 'Qal - Perfect' in parse or 'Qal - Conjunctive perfect' in parse


def letters(pairs):
    """{(word, plain): letters} for pointed Hebrew words, from the cache and, for new words, from the library."""
    known = {}
    if os.path.exists(CACHE):
        with open(CACHE, encoding='utf8') as f:
            saved = json.load(f)
        if saved.get('version') == VERSION:
            known = saved['letters']
    key = lambda w, p: w + ('|plain' if p else '')
    new = sorted({(w, p) for w, p in pairs if key(w, p) not in known})
    if new:
        if not ready():
            sys.exit('Hebrew pronunciation letters need the library: cd scripts/translit && npm install --ignore-scripts')
        for i in range(0, len(new), BATCH):
            part = new[i:i + BATCH]
            r = subprocess.run(['node', os.path.join(HERE, 'translit.mjs')], input=json.dumps(part, ensure_ascii=False),
                               capture_output=True, text=True, check=True)
            for (w, p), got in zip(part, json.loads(r.stdout)):
                known[key(w, p)] = got
            print('pronunciation letters: %d of %d new words' % (min(i + BATCH, len(new)), len(new)), flush=True)
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, 'w', encoding='utf8') as f:
            json.dump({'version': VERSION, 'letters': known}, f, ensure_ascii=False, separators=(',', ':'))
    return {(w, p): known[key(w, p)] for w, p in pairs if known.get(key(w, p))}


def load(bsb_tsv):
    """Letters for every Hebrew and Aramaic word of the Berean tables, as {(word, plain(parsing)): letters}."""
    pairs = set()
    with open(bsb_tsv, encoding='utf8') as f:
        f.readline()
        for line in f:
            p = line.split('\t', 10)
            if len(p) > 9 and p[4] in ('Hebrew', 'Aramaic') and p[5].strip():
                pairs.add((p[5].strip(), plain(p[9])))
    return letters(pairs)
