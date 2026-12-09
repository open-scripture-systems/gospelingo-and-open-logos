"""Abbott-Smith definitions from STEPBible TBESG, cleaned for the Greek Word Study page.

TBESG (Translators Brief lexicon of Extended Strongs for Greek) is by STEPBible.org and Tyndale House Cambridge,
CC BY 4.0, https://STEPBible.github.io/STEPBible-Data . Its brief definitions are G. Abbott-Smith, A Manual Greek
Lexicon of the New Testament (1922, public domain), with a few from Middle Liddell. Changes made here (the licence
asks for a note): the markup is reduced to bold, italic, line breaks and one synonym block; verse references in the
New Testament become links to this site's reader; other references stay plain text; the source mark at the end is
shown as a credit line instead.
"""
import html
import re

NT = ['Mat', 'Mrk', 'Luk', 'Jhn', 'Act', 'Rom', '1Co', '2Co', 'Gal', 'Eph', 'Php', 'Col', '1Th', '2Th', '1Ti', '2Ti',
      'Tit', 'Phm', 'Heb', 'Jas', '1Pe', '2Pe', '1Jn', '2Jn', '3Jn', 'Jud', 'Rev']
ALIAS = {'Jude': 'Jud', 'Luke': 'Luk', 'Mark': 'Mrk', 'John': 'Jhn', 'Matt': 'Mat', 'Acts': 'Act', '1Cor': '1Co',
         '2Cor': '2Co', '1Tim': '1Ti', '2Tim': '2Ti', '1Pet': '1Pe', '2Pet': '2Pe', 'Phil': 'Php', '1Jo': '1Jn'}
ONE_CHAPTER = {'Phm', '2Jn', '3Jn', 'Jud'}
SOURCES = {'AS': 'Abbott-Smith', 'ML': 'Middle Liddell'}
TAG = re.compile(r'<[^>]*>')
REF = re.compile(r"^<\s*ref\s*=\s*'([^']*)'\s*>$", re.I)
NAME = re.compile(r'^<\s*(/?)\s*([a-zA-Z]+)')


def ref_target(r):
    """'Mat.5.43' or 'Jude.12' or '1Pe.2.17; 3.10' -> 'Mat.5.43' (reader hash), or None if not an NT verse."""
    m = re.match(r'\s*([1-3]?[A-Za-z]+)\.(\d+)(?:\.(\d+))?', r)
    if not m:
        return None
    b = ALIAS.get(m.group(1), m.group(1))
    if b not in NT:
        return None
    c, v = int(m.group(2)), m.group(3)
    if v is None:
        if b not in ONE_CHAPTER:
            return '%s.%d' % (b, c)
        c, v = 1, m.group(2)
    return '%s.%d.%d' % (b, c, int(v))


def clean(defn, link=lambda t: '../reader/#' + t):
    """Return (safe_html, source_name). Only <b>, <i>, <br>, <a href> and <span class="lx-syn"> come out."""
    s = defn.strip()
    src = ''
    m = re.search(r'\((AS|ML)\)\s*$', s)
    if m:
        src, s = SOURCES[m.group(1)], s[:m.start()].rstrip()
    out, stack, ref_depth = [], [], 0
    pos = 0
    for t in TAG.finditer(s):
        text = s[pos:t.start()]
        pos = t.end()
        if text:
            out.append(html.escape(html.unescape(text).replace('__', ''), quote=False))
        tag = t.group(0)
        r = REF.match(tag)
        if r:
            ref_depth += 1
            if ref_depth == 1:
                tgt = ref_target(r.group(1))
                if tgt:
                    out.append('<a href="%s">' % html.escape(link(tgt)))
                    stack.append('a')
                else:
                    stack.append('ref')
            continue
        n = NAME.match(tag)
        if not n:
            continue
        close, name = n.group(1) == '/', n.group(2).lower()
        if name == 'ref':
            if close and ref_depth:
                ref_depth -= 1
                if ref_depth == 0:
                    while stack:
                        top = stack.pop()
                        if top in ('a', 'ref'):
                            if top == 'a':
                                out.append('</a>')
                            break
                        out.append('</%s>' % ('span' if top == 're' else top))
            continue
        if name == 'br':
            out.append('<br>')
        elif name in ('b', 'i', 're'):
            if not close:
                out.append('<span class="lx-syn">' if name == 're' else '<%s>' % name)
                stack.append(name)
            elif name in stack:
                while stack:
                    top = stack.pop()
                    if top == 'a':
                        out.append('</a>')
                    elif top != 'ref':
                        out.append('</%s>' % ('span' if top == 're' else top))
                    if top == name:
                        break
                    if top in ('a', 'ref'):
                        ref_depth = 0
        # every other tag (lb, note, author, date, def, greek, corr) is dropped, its text kept
    tail = s[pos:]
    if tail:
        out.append(html.escape(html.unescape(tail).replace('__', ''), quote=False))
    while stack:
        top = stack.pop()
        if top != 'ref':
            out.append('</%s>' % ('span' if top == 're' else top))
    h = ''.join(out)
    h = re.sub(r'^(\s*<br>\s*)+|(\s*<br>\s*)+$', '', h)
    h = re.sub(r'(\s*<br>\s*){2,}', '<br>', h)
    return h.strip(), src


def load(path, keys=None):
    """{extended Strong's: (safe_html, source)} for the keys given (all if None)."""
    out = {}
    for line in open(path, encoding='utf-8-sig'):
        p = line.rstrip('\n').split('\t')
        if len(p) > 7 and re.match(r'^G\d{4,5}[A-Za-z]?$', p[0]) and (keys is None or p[0] in keys):
            h, src = clean(p[7])
            if h:
                out[p[0]] = (h, src)
    return out
