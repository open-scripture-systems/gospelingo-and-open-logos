"""Exegetical guide for a passage: one entry per Greek word, built only from open data.

For each word: lemma, Strong's, parse, gloss, how often the lemma occurs in the NT and in this book, how each open
translation renders it here, and textual notes from TAGNT (editions that differ, words other editions add or have
instead). Also a passage summary: rare words (NT count at or under RARE), lemmas repeated in the passage, and the
places where the Greek editions differ.
"""
import re
from collections import Counter

from .filters import parse_morph, parse_range
from .build import BOOKS

RARE = 10
ALL_EDITIONS = 'NA28+NA27+Tyn+SBL+WH+Treg+TR+Byz'
EDITION_NAMES = {'NA28': 'Nestle-Aland 28', 'NA27': 'Nestle-Aland 27', 'Tyn': 'Tyndale House GNT', 'SBL': 'SBL GNT',
                 'WH': 'Westcott and Hort', 'Treg': 'Tregelles', 'TR': 'Textus Receptus', 'Byz': 'Byzantine'}


VAR_RE = re.compile(r'^\s*(\S+)\s*\(\w=([^)]*)\)\s*<?([^>-]*?)>?\s*-\s*G\d+\S*\s*in:\s*(\S+)')


def clean_variant(text):
    """'υἱός (T=huios) son - G5207=N-NSM in: Tyn+TR+Byz' -> 'υἱός (son) in Tyn, TR, Byz'."""
    out = []
    for part in re.split(r';\s*', text or ''):
        m = VAR_RE.match(part)
        if m:
            g, _, gloss, eds = m.groups()
            out.append('%s (%s) in %s' % (g, gloss.strip() or m.group(2), ', '.join(eds.split('+'))))
        elif part.strip():
            out.append(part.strip())
    return '; '.join(out)


def _missing(editions):
    have = set(editions.split('+'))
    return [e for e in ALL_EDITIONS.split('+') if e not in have]


def guide(con, spec, versions=('BSB', 'ULT', 'UST')):
    book, (c1, v1), (c2, v2) = parse_range(spec)
    if book not in BOOKS:
        raise ValueError('unknown book %r' % book)
    lo, hi = c1 * 1000 + v1, c2 * 1000 + v2
    rows = con.execute('SELECT * FROM word WHERE book=? AND (ch*1000+vs) BETWEEN ? AND ? ORDER BY ch, vs, wn',
                       (book, lo, hi)).fetchall()
    keys = sorted({r['skey'] for r in rows})
    nt = dict(con.execute('SELECT skey, count(*) FROM word WHERE skey IN (%s) GROUP BY skey' % ','.join('?' * len(keys)),
                          keys).fetchall()) if keys else {}
    inbook = dict(con.execute('SELECT skey, count(*) FROM word WHERE book=? AND skey IN (%s) GROUP BY skey'
                              % ','.join('?' * len(keys)), [book] + keys).fetchall()) if keys else {}
    added = {}
    for r in con.execute('SELECT * FROM variant_word WHERE book=? AND (ch*1000+vs) BETWEEN ? AND ? ORDER BY ch, vs, wn',
                         (book, lo, hi)):
        added.setdefault((r['ch'], r['vs']), []).append(
            {'greek': r['greek'], 'gloss': r['gloss_en'], 'lemma': r['lemma'], 'strongs': r['skey'],
             'in': r['editions'].split('+')})
    inpassage = Counter(r['skey'] for r in rows)
    verses, notes = [], []
    for r in rows:
        ref = '%s %d:%d' % (r['book'], r['ch'], r['vs'])
        if not verses or verses[-1]['ref'] != ref:
            verses.append({'ref': ref, 'words': [], 'added_in_other_editions': added.get((r['ch'], r['vs']), [])})
            runs = []
            for a in verses[-1]['added_in_other_editions']:
                if runs and runs[-1][0] == a['in']:
                    runs[-1][1].append(a)
                else:
                    runs.append((a['in'], [a]))
            for eds, ws in runs:
                notes.append({'ref': ref, 'kind': 'added', 'text': '%s adds %s (%s)' % (
                    ', '.join(eds), ' '.join(x['greek'] for x in ws),
                    ' '.join(re.sub(r'[\[\]<>]', '', x['gloss']) for x in ws))})
        rend = {x['version']: x['english'] for x in con.execute(
            'SELECT version, english FROM rendering WHERE word_id=?', (r['id'],))}
        missing = _missing(r['editions'])
        w = {'greek': r['greek'], 'translit': r['translit'], 'lemma': r['lemma'], 'strongs': r['skey'],
             'gloss': r['gloss_en'], 'lex_gloss': r['lex_gloss'], 'morph': parse_morph(r['morph']),
             'nt_count': nt.get(r['skey'], 0), 'book_count': inbook.get(r['skey'], 0),
             'passage_count': inpassage[r['skey']], 'rare': nt.get(r['skey'], 0) <= RARE,
             'renderings': {v: rend.get(v) for v in versions},
             'not_in': missing, 'instead': r['meaning_var'] or None, 'spelling': r['spelling_var'] or None}
        if missing and not r['meaning_var']:
            notes.append({'ref': ref, 'kind': 'omitted', 'text': '%s (%s) is left out in %s' % (
                r['greek'], re.sub(r'[\[\]<>]', '', r['gloss_en']), ', '.join(missing))})
        if r['meaning_var']:
            notes.append({'ref': ref, 'kind': 'different', 'text': 'NA28 %s, but %s' % (r['greek'], clean_variant(r['meaning_var']))})
        verses[-1]['words'].append(w)
    seen, rare, repeated = set(), [], []
    for r in rows:
        if r['skey'] in seen:
            continue
        seen.add(r['skey'])
        n = nt.get(r['skey'], 0)
        item = {'lemma': r['lemma'], 'strongs': r['skey'], 'gloss': r['lex_gloss'], 'nt_count': n,
                'passage_count': inpassage[r['skey']]}
        if n <= RARE:
            rare.append(item)
        if inpassage[r['skey']] >= 3 and parse_morph(r['morph'])['pos'] in ('noun', 'verb', 'adjective'):
            repeated.append(item)
    repeated.sort(key=lambda x: -x['passage_count'])
    return {'range': spec, 'words': len(rows), 'verses': verses, 'rare': rare, 'repeated': repeated,
            'textual_notes': notes, 'editions': EDITION_NAMES}
