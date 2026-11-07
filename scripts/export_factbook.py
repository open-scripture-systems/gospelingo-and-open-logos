"""Export NT people, places and things (TIPNR joined to TAGNT) for the static Factbook page."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, factbook
from ows.build import BOOKS

con = api.connect()
ids = [r[0] for r in con.execute('SELECT DISTINCT n.entity_id FROM entity_name n JOIN word w ON w.strongs = n.strongs')]
names = {}
for r in con.execute('SELECT id, name, kind FROM entity'):
    names.setdefault((r['name'], r['kind']), []).append(r['id'])
out = {'books': BOOKS, 'e': {}}
for i in ids:
    e = factbook.entry(con, i)
    refs = [BOOKS.index(r.split()[0]) * 1000000 + int(r.split()[1].split(':')[0]) * 1000 + int(r.split(':')[1]) for r in e['refs']]
    out['e'][i] = [e['name'], e['kind'], e['desc'], e['brief'], e['short'], e['lat'], e['lon'],
                   [[x for x in (e[k] or '').split('; ') if x] for k in ('parents', 'siblings', 'partners', 'children')], refs,
                   sorted({n[:5] for n in e['nt_names'] if n.startswith('G')})]
# resolve relation names to NT entity ids where the name is unique among NT people
person_by_name = {}
for i, v in out['e'].items():
    if v[1] == 'person':
        person_by_name.setdefault(v[0], []).append(i)
out['person_by_name'] = {k: v[0] for k, v in person_by_name.items() if len(v) == 1}
need = {g for v in out['e'].values() for g in v[9]}
out['lex'] = {r['skey']: r['lemma'] for r in con.execute('SELECT skey, lemma FROM word GROUP BY skey') if r['skey'] in need}
json.dump(out, open('frontends/factbook.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(ids), 'entities', os.path.getsize('frontends/factbook.json'), 'bytes')
