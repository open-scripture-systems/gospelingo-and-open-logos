"""Bible Browser: find NT verses that meet several conditions at once, with result charts.

A condition matches one Greek word and may combine: lemma (Strong's), entity (a TIPNR person, place or thing),
and grammar fields (pos, tense, voice, mood, person, case, number, gender). A verse matches when every condition
is met by some word in it. Results come with counts by book and by matched form.
"""
from collections import Counter, OrderedDict

from .api import normalize_strongs
from .build import BOOKS
from .filters import parse_morph

GRAMMAR = ('pos', 'tense', 'voice', 'mood', 'person', 'case', 'number', 'gender')


def _word_matches(con, cond):
    sql, args = 'SELECT w.id, w.book, w.ch, w.vs, w.morph, w.greek FROM word w', []
    where = []
    if cond.get('lemma'):
        where.append('w.skey = ?')
        args.append(normalize_strongs(cond['lemma']))
    if cond.get('entity'):
        sql += ' JOIN entity_name n ON n.strongs = w.strongs'
        where.append('n.entity_id = ?')
        args.append(cond['entity'])
    gram = {k: v for k, v in cond.items() if k in GRAMMAR and v}
    if not where and not gram:
        raise ValueError('a condition needs a lemma, an entity or a grammar field')
    if where:
        sql += ' WHERE ' + ' AND '.join(where)
    for r in con.execute(sql, args):
        if gram:
            p = parse_morph(r['morph'])
            if any(p.get(k) != v for k, v in gram.items()):
                continue
        yield r


def search(con, conds, limit=None):
    if not conds:
        raise ValueError('give at least one condition')
    verse_sets, hits = [], {}
    for i, c in enumerate(conds):
        vs = set()
        for r in _word_matches(con, c):
            key = (BOOKS.index(r['book']), r['ch'], r['vs'])
            vs.add(key)
            hits.setdefault(key, []).append((i, r['greek'], r['morph']))
        verse_sets.append(vs)
    keys = sorted(set.intersection(*verse_sets))
    by_book = OrderedDict((b, 0) for b in BOOKS)
    forms = Counter()
    for k in keys:
        by_book[BOOKS[k[0]]] += 1
        for i, g, m in hits[k]:
            forms[(i, m)] += 1
    texts = {}
    for k in keys[:limit] if limit else keys:
        t = con.execute('SELECT text FROM verse_text WHERE bookno=? AND ch=? AND vs=?', k).fetchone()
        texts[k] = t[0] if t else ''
    return {'count': len(keys), 'by_book': [{'book': b, 'count': n} for b, n in by_book.items() if n],
            'forms': [{'condition': i, 'code': m, 'count': n} for (i, m), n in forms.most_common(20)],
            'verses': [{'ref': '%s %d:%d' % (BOOKS[k[0]], k[1], k[2]), 'text': texts[k],
                        'matched': [g.replace('¶', '') for _, g, _ in hits[k]]} for k in (keys[:limit] if limit else keys)]}
