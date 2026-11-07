"""Export every Hebrew OT lemma (TAHOT, BSB renderings) for the Hebrew Word Study page, in the same shape as lexicon.json."""
import json, os, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api
from ows.hebrew import OT, NAMES

V = ('BSB', 'TAHOT')
B36 = '0123456789abcdefghijklmnopqrstuvwxyz'


def base36(n):
    s = ''
    while True:
        n, r = divmod(n, 36)
        s = B36[r] + s
        if not n:
            return s

TOP = 9
con = api.connect()
occ = defaultdict(list); forms = defaultdict(Counter); info = {}
for r in con.execute('SELECT id, key, bookno, ch, vs, hebrew, gloss, lemma, lex_gloss FROM hword ORDER BY id'):
    occ[r['key']].append((r['id'], r['bookno'] * 1000000 + r['ch'] * 1000 + r['vs']))
    forms[r['key']][(r['gloss'].replace('/', ' ').replace('<', '').replace('>', '').strip(), r['hebrew'].replace('/', '').replace('\\', ''))] += 1
    info.setdefault(r['key'], Counter())[(r['lemma'], r['lex_gloss'])] += 1
sense = {v: {} for v in V}
for r in con.execute('SELECT word_id, version, norm FROM hrendering'):
    sense[r['version']][r['word_id']] = api.sense_key(r['norm'])
bsb_by_label = defaultdict(Counter)
for k, items in occ.items():
    for wid, _ in items:
        lab = sense['BSB'].get(wid)
        if lab:
            bsb_by_label[lab][k] += 1
out = {'lang': 'he', 'books': OT, 'names': NAMES, 'versions': V, 'ring': ['TAHOT', 'BSB'], 'start': 'H2617A',
       'chips': ['H2617A', 'H0539', 'H7965G', 'H6664', 'H0571', 'H3519', 'H7307G', 'H8085'], 'lemmas': {}}
for k, items in occ.items():
    (lem, gloss), _ = info[k].most_common(1)[0]
    by = [0] * len(OT)
    for _, ref in items:
        by[ref // 1000000] += 1
    rings = {}
    for v in V:
        labs = [sense[v].get(wid) for wid, _ in items]
        top = [l for l, _ in Counter(l for l in labs if l).most_common(TOP)]
        idx = {l: i for i, l in enumerate(top)}
        rings[v] = [top, [idx.get(l, len(top)) if l else -1 for l in labs]]
    main = rings['BSB'][0][0] if rings['BSB'][0] else None
    same = [[o, n] for o, n in bsb_by_label[main].most_common(12) if o != k and n >= 2][:6] if main else []
    refs = [ref for _, ref in items]
    enc = [refs[0]] + [b - a for a, b in zip(refs, refs[1:])]
    refs_s = '.'.join(base36(x) for x in enc)
    for v in V:
        rings[v][1] = ''.join('-' if i < 0 else str(i) for i in rings[v][1])
    out["lemmas"][k] = [lem or k, gloss, refs_s, 0,
                        [[g, h, n] for (g, h), n in forms[k].most_common(3)], rings, same]
out['chips'] = [next((k for k in sorted(out['lemmas']) if k.startswith(c[:5])), None) if c not in out['lemmas'] else c for c in out['chips']]
out['chips'] = [c for c in out['chips'] if c]
json.dump(out, open('frontends/hlexicon.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out['lemmas']), 'lemmas', os.path.getsize('frontends/hlexicon.json'), 'bytes', 'chips', out['chips'])
