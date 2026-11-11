"""Japanese texts and the seed-glossary matcher behind the Japanese word study.

How a rendering is found (transparent, no AI guess):
1. The seed glossary (data/ja-seed-glossary.tsv) lists, for a Strong's number, a few Japanese renderings,
   each with the literal strings that count as that rendering (kanji and kana spellings, verb stems).
2. For every verse where the Greek word occurs (STEPBible TAGNT, NA28 words plus Byzantine-only words),
   the verse text of each Japanese Bible is searched for those strings. Longer strings win where two overlap.
3. The result per verse is the rendering(s) found, or "not found". It is automatic and unchecked: a string
   found in the verse may translate a different Greek word, and a rendering outside the glossary is missed.

Counts are verses, not words: a verse that has the Greek word twice counts once.
"""
import os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, 'data', 'raw')
GLOSSARY = os.path.join(ROOT, 'data', 'ja-seed-glossary.tsv')

# TAGNT book code -> (jpnm USFM file, OSIS name, USFM code, Japanese name)
BOOKS = {
    'Mrk': ('71-MRKjpnm.usfm', 'Mark', 'MRK', 'マルコ'),
    'Jhn': ('73-JHNjpnm.usfm', 'John', 'JHN', 'ヨハネ'),
}
# Version code -> (Japanese name, English description, licence, short ring label)
VERSIONS = {
    'jpnm': ('フリーダム聖書', 'Japanese Freedom Bible, eBible.org 2026 draft', 'public domain', 'フリーダム'),
    'kougo': ('口語訳', 'Kougo-yaku 1954/1955, Japan Bible Society', 'public domain in Japan', '口語訳'),
    'bungo': ('文語訳', 'Bungo-yaku: Taisho revision NT 1917, CrossWire JapBungo', 'public domain', '文語訳'),
}


def usfm_verses(path):
    """Verse text of a USFM book with footnotes, cross references and markers removed; {(ch, vs): text}."""
    out, ch, v = {}, 0, None
    with open(path, encoding='utf-8') as f:
        lines = f.read().splitlines()
    for line in lines:
        line = line.strip()
        m = re.match(r'\\c (\d+)', line)
        if m:
            ch, v = int(m.group(1)), None
            continue
        m = re.match(r'\\v (\d+)(?:-\d+)?\s*(.*)', line)
        if m:
            v = int(m.group(1))
            line = m.group(2)
            out[(ch, v)] = ''
        elif v is None or re.match(r'\\(id|ide|h|toc\d|mt\d|ms\d?|s\d?|r|d|sp|cl)\b', line):
            continue
        line = re.sub(r'\\f \+ .*?\\f\*\s?', '', line)
        line = re.sub(r'\\x \+ .*?\\x\*\s?', '', line)
        line = re.sub(r'\\w ([^|\\]*)\|[^\\]*\\w\*', r'\1', line)
        line = re.sub(r'\\\+?\w+\*?\s?', '', line)
        out[(ch, v)] += line.strip()
    return out


def osis_verses(path, name):
    """Verse text of one book of an OSIS file, ruby glosses dropped; {(ch, vs): text}."""
    with open(path, encoding='utf-8') as f:
        t = f.read()
    out = {}
    for m in re.finditer(r'<verse (?:sID="[^"]+" )?osisID="%s\.(\d+)\.(\d+)"\s*(/?)>' % name, t):
        end = t.find('</verse>' if not m.group(3) else '<verse eID', m.end())
        s = re.sub(r'<title.*?</title>', '', t[m.end():end], flags=re.S)
        s = re.sub(r'<note.*?</note>', '', s, flags=re.S)
        out[(int(m.group(1)), int(m.group(2)))] = re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', s))
    return out


# KJV versification (the SWORD module's), verses per chapter for the books up to John
KJV = {
    'Matt': [25, 23, 17, 25, 48, 34, 29, 34, 38, 42, 30, 50, 58, 36, 39, 28, 27, 35, 30, 34, 46, 46, 39, 51, 46, 75, 66, 20],
    'Mark': [45, 28, 35, 41, 43, 56, 37, 38, 50, 52, 33, 44, 37, 72, 47, 20],
    'Luke': [80, 52, 38, 44, 39, 49, 50, 56, 62, 42, 54, 59, 35, 35, 32, 31, 37, 43, 48, 47, 38, 71, 56, 53],
    'John': [51, 25, 36, 54, 47, 71, 53, 59, 41, 42, 57, 50, 38, 31, 27, 33, 26, 40, 42, 31, 25],
}
BUNGO = os.path.join(RAW, 'jpn-bungo', 'sword', 'modules', 'texts', 'ztext', 'japbungo')


def sword_nt(module_dir, name):
    """Verses of one Gospel from a SWORD zText module (KJV versification); {(ch, vs): text}.

    Index layout: entry 0 empty, 1 testament heading, then per book a book heading, and per chapter a chapter
    heading followed by its verses. Each index entry is (block u32, offset u32, size u16); each block entry is
    (offset u32, compressed size u32, size u32); blocks are zlib-compressed.
    """
    import struct, zlib
    def rd(f):
        with open(os.path.join(module_dir, f), 'rb') as h:
            return h.read()
    bzs, bzv, bzz = rd('nt.bzs'), rd('nt.bzv'), rd('nt.bzz')
    cache = {}

    def entry(i):
        blk, off, size = struct.unpack('<IIH', bzv[i * 10:i * 10 + 10])
        if blk not in cache:
            o, cs, _ = struct.unpack('<III', bzs[blk * 12:blk * 12 + 12])
            cache[blk] = zlib.decompress(bzz[o:o + cs])
        return cache[blk][off:off + size].decode('utf-8')

    i = 2
    for b, chapters in KJV.items():
        i += 1  # book heading
        if b != name:
            i += sum(1 + n for n in chapters)
            continue
        out = {}
        for ch, n in enumerate(chapters, 1):
            i += 1  # chapter heading
            for vs in range(1, n + 1):
                t = re.sub(r'<note.*?</note>', '', entry(i), flags=re.S)
                t = re.sub(r'<title.*?</title>', '', t, flags=re.S)
                t = re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', t))
                if t:
                    out[(ch, vs)] = t
                i += 1
        return out
    raise KeyError(name)


def load_texts(book):
    """{version: {(ch, vs): text}} for the versions present on disk."""
    usfm, osis, _, _ = BOOKS[book]
    out = {'jpnm': usfm_verses(os.path.join(RAW, 'jpnm', 'usfm', usfm)),
           'kougo': osis_verses(os.path.join(RAW, 'jpn-kougo', 'jpn-kougo.osis.xml'), osis)}
    if os.path.isdir(BUNGO):  # optional: fetched by scripts/fetch_data.sh
        out['bungo'] = sword_nt(BUNGO, osis)
    return out


def norm(s):
    """Width-normalise for matching (full-width and half-width forms compare equal)."""
    return unicodedata.normalize('NFKC', s)


def labels(renderings):
    return [label for label, _ in renderings if label is not None]


def read_glossary(path=GLOSSARY):
    """{strongs: [(label, [strings])]} from the seed glossary.

    Line format (tab separated): G2112<TAB>すぐ=すぐ,直ぐ;直ちに=直ちに,ただちに<TAB>optional note.
    A rendering with no '=' matches its own label only. A chunk starting with '!' lists blockers: strings that
    are not this word (弟子 is not 子 'son'); they take their place in the verse so a shorter string inside them
    is not counted. Lines starting with # are comments.
    """
    out = {}
    with open(path, encoding='utf-8') as f:
        for n, line in enumerate(f, 1):
            line = line.rstrip('\n')
            if not line.strip() or line.startswith('#'):
                continue
            parts = line.split('\t')
            key = parts[0].strip()
            assert re.match(r'^G\d{4}[A-Z]?$', key), (n, key)
            assert key not in out, ('duplicate', key)
            ren = []
            for chunk in parts[1].split(';'):
                chunk = chunk.strip()
                if not chunk:
                    continue
                if chunk.startswith('!'):
                    ren.append((None, [norm(a.strip()) for a in chunk[1:].split(',') if a.strip()]))
                    continue
                label, _, alts = chunk.partition('=')
                strings = [norm(a.strip()) for a in alts.split(',') if a.strip()] or [norm(label.strip())]
                ren.append((label.strip(), strings))
            out[key] = ren
    return out


def find(text, renderings):
    """Renderings found in a verse: [(label, matched string)], longest strings first, overlaps dropped."""
    text = norm(text)
    cands = sorted(((s, label) for label, strings in renderings for s in strings), key=lambda x: -len(x[0]))
    taken, found = [False] * len(text), []
    for s, label in cands:
        start = 0
        while True:
            i = text.find(s, start)
            if i < 0:
                break
            if not any(taken[i:i + len(s)]):
                for j in range(i, i + len(s)):
                    taken[j] = True
                if label is not None and label not in [f[0] for f in found]:
                    found.append((label, s))
            start = i + 1
    order = [label for label, _ in renderings if label is not None]
    return sorted(found, key=lambda f: order.index(f[0]))
