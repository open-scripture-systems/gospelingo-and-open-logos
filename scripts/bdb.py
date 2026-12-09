"""Brown-Driver-Briggs entries for the Hebrew Word Study page, from the Open Scriptures Hebrew Lexicon.

Source: openscriptures/HebrewLexicon BrownDriverBriggs.xml, released under CC BY 4.0 by the Open Scriptures Hebrew Bible
Project; the BDB text itself (1906) is in the public domain. The project calls the file a work in progress and marks each
entry with a status; only "done" entries are shown as checked by them. Entries are tied to Strong's numbers through the
OSHB Lexical Index (LexicalIndex.xml, CC BY 4.0), which the Hebrew page already uses for word families.

Changes made here: the markup is reduced to bold (headwords and definitions), italic (parts of speech, stems, other
languages) and line breaks between senses; references become links to this site's reader; page numbers and the status
marks are left out of the text (the status is shown as a label instead).
"""
import html
import re
import xml.etree.ElementTree as ET

NS = '{http://openscriptures.github.com/morphhb/namespace}'
OSIS = {'Gen': 'Gen', 'Exod': 'Exo', 'Lev': 'Lev', 'Num': 'Num', 'Deut': 'Deu', 'Josh': 'Jos', 'Judg': 'Jdg', 'Ruth': 'Rut',
        '1Sam': '1Sa', '2Sam': '2Sa', '1Kgs': '1Ki', '2Kgs': '2Ki', '1Chr': '1Ch', '2Chr': '2Ch', 'Ezra': 'Ezr', 'Neh': 'Neh',
        'Esth': 'Est', 'Job': 'Job', 'Ps': 'Psa', 'Prov': 'Pro', 'Eccl': 'Ecc', 'Song': 'Sng', 'Isa': 'Isa', 'Jer': 'Jer',
        'Lam': 'Lam', 'Ezek': 'Ezk', 'Dan': 'Dan', 'Hos': 'Hos', 'Joel': 'Jol', 'Amos': 'Amo', 'Obad': 'Oba', 'Jonah': 'Jon',
        'Mic': 'Mic', 'Nah': 'Nam', 'Hab': 'Hab', 'Zeph': 'Zep', 'Hag': 'Hag', 'Zech': 'Zec', 'Mal': 'Mal'}


def ref_target(r):
    m = re.match(r'([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)', r or '')
    return '%s.%s.%s' % (OSIS[m.group(1)], m.group(2), m.group(3)) if m and m.group(1) in OSIS else None


def render(el, link):
    """Safe html for one element and its children: only <b>, <i>, <br>, <a href> and <span lang dir> come out."""
    out = []
    tag = el.tag.replace(NS, '')
    inner = lambda: ''.join([html.escape(el.text or '', quote=False)] + [render(c, link) + html.escape(c.tail or '', quote=False) for c in el])
    if tag in ('status', 'page'):
        return ''
    if tag == 'w':
        return '<b><span lang="he" dir="rtl">%s</span></b>' % inner()
    if tag == 'def':
        return '<b>%s</b>' % inner()
    if tag in ('pos', 'stem', 'asp', 'em', 'foreign'):
        return '<i>%s</i>' % inner()
    if tag == 'sense':
        return '<br>%s' % inner()
    if tag == 'ref':
        t = ref_target(el.get('r'))
        return '<a href="%s">%s</a>' % (html.escape(link(t)), inner()) if t else inner()
    return inner()


def load(bdb_path, index_path, link=lambda t: '../reader/#' + t):
    """{'H2617': [(safe html, status), ...]} for every Strong's number the Lexical Index ties to a BDB entry."""
    entries = {}
    for e in ET.parse(bdb_path).getroot().iter(NS + 'entry'):
        st = e.find(NS + 'status')
        h = re.sub(r'\s+', ' ', render(e, link)).strip()
        h = re.sub(r'^(<br>\s*)+|(\s*<br>)+$', '', h)
        if h:
            entries[e.get('id')] = (h, (st.text or '').strip() if st is not None else '')
    out = {}
    for e in ET.parse(index_path).getroot().iter(NS + 'entry'):
        x = e.find(NS + 'xref')
        if x is None or not (x.get('strong') or '').isdigit() or x.get('bdb') not in entries:
            continue
        key = 'H%04d' % int(x.get('strong'))
        if entries[x.get('bdb')] not in out.get(key, []):
            out.setdefault(key, []).append(entries[x.get('bdb')])
    return out
