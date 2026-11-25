"""Turn the repo's open sources into benchmark JSONL files under data/bench-texts/ (gitignored).

    python3 -m bench.text.engine.importers [--raw DIR] [--db FILE] [--jpnm DIR] [--out DIR] [id ...]

Defaults: --raw data/raw, --db data/ows.sqlite (filled by scripts/fetch_data.sh). Sources are read only.
Ids: bsb ult ust web kjv kougo bungo jpnm (all by default; missing sources are skipped with a note).
"""
import argparse
import glob
import os
import re
import sqlite3
import sys

from . import refs, textio

ROOT = textio.ROOT


# ---------------------------------------------------------------- USFM (ULT, UST, JPNM)

_DROP_LINE = re.compile(r'^\\(id|ide|h|toc\d|mt\d?|ms\d?|mr|s\d?|sr|r|rem|cl|cp|sp|d|usfm|sts|ip|is\d?|imt\d?)\b')


def usfm_verses(text, book):
    """Yield (ref, plain_text) from a USFM book. Handles unfoldingWord alignment markup and footnotes."""
    text = re.sub(r'\\zaln-s\s*\|[^\\]*?\\\*', '', text)
    text = re.sub(r'\\zaln-e\\\*', '', text)
    text = re.sub(r'\\w\s+([^|\\]*?)\|[^\\]*?\\w\*', r'\1', text)
    text = re.sub(r'\\w\s+([^\\]*?)\\w\*', r'\1', text)
    text = re.sub(r'\\f\s.*?\\f\*', '', text, flags=re.S)
    text = re.sub(r'\\x\s.*?\\x\*', '', text, flags=re.S)
    text = re.sub(r'\\fe\s.*?\\fe\*', '', text, flags=re.S)
    ch, vs, vs_end, buf = 0, None, None, []
    out = []

    def flush():
        if vs is not None:
            t = re.sub(r'\\\+?[a-z0-9-]+\*?', ' ', ' '.join(buf)).replace('\\*', ' ')
            t = re.sub(r'\s+', ' ', t).strip()
            t = re.sub(r'\s+([,.;:!?\u2019\u201d)\]])', r'\1', t)
            t = re.sub(r'([\u2018\u201c(\[])\s+', r'\1', t)
            out.append(braces_to_added(refs.fmt(book, ch, vs), t))
            for extra in range(vs + 1, (vs_end or vs) + 1):
                out.append({'ref': refs.fmt(book, ch, extra), 'text': '', 'merged_into': refs.fmt(book, ch, vs)})

    for line in text.splitlines():
        s = line.strip()
        if not s or _DROP_LINE.match(s):
            continue
        m = re.match(r'\\c\s+(\d+)', s)
        if m:
            flush()
            ch, vs, vs_end, buf = int(m.group(1)), None, None, []
            continue
        # A line may hold several verses.
        parts = re.split(r'\\v\s+(\d+)(?:-(\d+))?\s*', s)
        if parts[0].strip() and vs is not None:
            buf.append(parts[0])
        for i in range(1, len(parts), 3):
            flush()
            vs, buf = int(parts[i]), [parts[i + 2]]
            vs_end = int(parts[i + 1]) if parts[i + 1] else None
    flush()
    return out


def braces_to_added(ref, text):
    """unfoldingWord texts mark words supplied by the translator with {braces}: keep the words, record spans."""
    if '{' not in text:
        return {'ref': ref, 'text': text}
    added, clean, start = [], [], None
    for ch in text:
        if ch == '{':
            start = len(clean)
        elif ch == '}':
            if start is not None and len(clean) > start:
                added.append([start, len(clean)])
            start = None
        else:
            clean.append(ch)
    return {'ref': ref, 'text': ''.join(clean), 'added': added}


def usfm_folder(folder, pattern='*.usfm'):
    out = []
    for path in sorted(glob.glob(os.path.join(folder, pattern))):
        with open(path, encoding='utf8') as f:
            text = f.read()
        m = re.search(r'^\\id\s+(\w+)', text, re.M)
        book = refs.book_code(m.group(1)) if m else None
        if book:
            out.extend(usfm_verses(text, book))
    return out


# ---------------------------------------------------------------- OSIS (KJV, Kougo, Bungo)

def osis_verses(text, ja=False):
    """Yield dicts {ref, text[, added]} from OSIS, container or milestone style. Japanese: furigana dropped,
    whitespace removed. KJV <transChange type="added"> becomes "added" spans."""
    text = re.sub(r'<note\b.*?</note>', '', text, flags=re.S)
    text = re.sub(r'<title\b.*?</title>', '', text, flags=re.S)
    out = []
    for m in re.finditer(r'<verse\b[^>]*?osisID="([^"]+)"[^>]*?(/?)>', text):
        ids = m.group(1).split()
        try:
            ref = refs.norm(ids[0])
            joined = [refs.norm(x) for x in ids[1:]]
        except ValueError:
            continue  # apocrypha or odd ids
        if m.group(2):  # milestone: runs to the matching eID or the next verse start
            sid = re.search(r'sID="([^"]+)"', m.group(0))
            end = text.find('eID="%s"' % sid.group(1), m.end()) if sid else -1
            if end < 0:
                end = text.find('<verse', m.end())
            else:
                end = text.rfind('<', m.end(), end)
        else:
            end = text.find('</verse>', m.end())
        seg = text[m.end():end if end >= 0 else len(text)]
        seg = re.sub(r'<transChange type="added">(.*?)</transChange>', '\x01\\1\x02', seg, flags=re.S)
        seg = re.sub(r'<[^>]+>', '', seg)
        seg = seg.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"')
        seg = re.sub(r'\s+', '' if ja else ' ', seg).strip()
        added, clean, start = [], [], None
        for ch in seg:
            if ch == '\x01':
                start = len(clean)
            elif ch == '\x02':
                if start is not None:
                    added.append([start, len(clean)])
                start = None
            else:
                clean.append(ch)
        rec = {'ref': ref, 'text': ''.join(clean).strip()}
        if added:
            rec['added'] = added
        out.append(rec)
        out.extend({'ref': j, 'text': '', 'merged_into': ref} for j in joined)
    return out


def osis_file(path, ja=False):
    with open(path, encoding='utf8') as f:
        return osis_verses(f.read(), ja=ja)


# ---------------------------------------------------------------- others

def vpl_file(path):
    """eBible VPL: 'GEN 1:1 text'. Books outside the 66 are dropped."""
    out = []
    with open(path, encoding='utf8') as f:
        for line in f:
            m = re.match(r'^(\w+)\s+(\d+):(\d+)\s+(.*)$', line.rstrip('\n'))
            if not m:
                continue
            b = refs.book_code(m.group(1))
            if b:
                out.append((refs.fmt(b, int(m.group(2)), int(m.group(3))), m.group(4).strip()))
    return out


def bsb_db(db):
    con = sqlite3.connect('file:%s?mode=ro' % db, uri=True)
    out = []
    for book, ch, vs, text in con.execute('SELECT book, ch, vs, text FROM bsb'):
        b = refs.book_code(book)
        if b and text:
            out.append((refs.fmt(b, ch, vs), text))
    con.close()
    return out


def sources(raw, db, jpnm):
    """id -> (description, callable returning records, path that must exist)."""
    return {
        'bsb': ('ows.sqlite table bsb', lambda: bsb_db(db), db),
        'ult': ('unfoldingWord ULT USFM (NT)', lambda: usfm_folder(os.path.join(raw, 'ult')), os.path.join(raw, 'ult')),
        'ust': ('unfoldingWord UST USFM (NT)', lambda: usfm_folder(os.path.join(raw, 'ust')), os.path.join(raw, 'ust')),
        'web': ('eBible engwebp VPL', lambda: vpl_file(os.path.join(raw, 'engwebp', 'vpl', 'engwebp_vpl.txt')),
                os.path.join(raw, 'engwebp', 'vpl', 'engwebp_vpl.txt')),
        'kjv': ('open-bibles eng-kjv.osis.xml', lambda: osis_file(os.path.join(raw, 'open-bibles', 'eng-kjv.osis.xml')),
                os.path.join(raw, 'open-bibles', 'eng-kjv.osis.xml')),
        'kougo': ('open-bibles jpn-kougo.osis.xml',
                  lambda: osis_file(os.path.join(raw, 'jpn-kougo', 'jpn-kougo.osis.xml'), ja=True),
                  os.path.join(raw, 'jpn-kougo', 'jpn-kougo.osis.xml')),
        'bungo': ('open-bibles jpn-bungo.osis.xml',
                  lambda: osis_file(os.path.join(raw, 'open-bibles', 'jpn-bungo.osis.xml'), ja=True),
                  os.path.join(raw, 'open-bibles', 'jpn-bungo.osis.xml')),
        'jpnm': ('eBible jpnm USFM', lambda: [dict(r, text=re.sub(r'\s+', '', r['text'])) for r in usfm_folder(jpnm, '*.usfm')],
                 jpnm),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--raw', default=os.path.join(ROOT, 'data', 'raw'))
    ap.add_argument('--db', default=os.path.join(ROOT, 'data', 'ows.sqlite'))
    ap.add_argument('--jpnm', default=None, help='folder of jpnm USFM files (default RAW/jpnm/usfm)')
    ap.add_argument('--out', default=textio.TEXTS)
    ap.add_argument('ids', nargs='*')
    a = ap.parse_args(argv)
    src = sources(a.raw, a.db, a.jpnm or os.path.join(a.raw, 'jpnm', 'usfm'))
    for tid in a.ids or list(src):
        desc, fn, need = src[tid]
        if not os.path.exists(need) or (os.path.isfile(need) and os.path.getsize(need) == 0):
            print('%-6s skipped: %s not found (%s)' % (tid, need, desc))
            continue
        n = textio.write_text(textio.text_path(tid, a.out), fn())
        print('%-6s %6d verses -> %s' % (tid, n, textio.text_path(tid, a.out)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
