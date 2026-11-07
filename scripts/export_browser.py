"""Export every NT verse (BSB text plus each Greek word's lemma, parse and person/place tag) for the Bible Browser page."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api
from ows.build import BOOKS
from ows.filters import parse_morph

con = api.connect()
lem, lem_i, codes, code_i, ents, ent_i = [], {}, [], {}, [], {}
ent_of = {}
for r in con.execute('SELECT n.strongs, n.entity_id, e.name, e.kind, e.brief FROM entity_name n JOIN entity e ON e.id = n.entity_id'):
    ent_of.setdefault(r['strongs'], (r['entity_id'], r['name'], r['kind'], r['brief']))
texts = {(r['bookno'], r['ch'], r['vs']): r['text'] for r in con.execute('SELECT * FROM verse_text')}
verses = {}
for r in con.execute('SELECT bookno, ch, vs, skey, morph, strongs, lemma, lex_gloss FROM word ORDER BY id'):
    if r['skey'] not in lem_i:
        lem_i[r['skey']] = len(lem); lem.append([r['skey'], r['lemma'], r['lex_gloss']])
    if r['morph'] not in code_i:
        code_i[r['morph']] = len(codes)
        p = parse_morph(r['morph']); codes.append({k: p[k] for k in ('pos', 'tense', 'voice', 'mood', 'case', 'number', 'person', 'gender') if k in p})
    e = ent_of.get(r['strongs'])
    ei = -1
    if e:
        if e[0] not in ent_i:
            ent_i[e[0]] = len(ents); ents.append(list(e))
        ei = ent_i[e[0]]
    verses.setdefault((r['bookno'], r['ch'], r['vs']), []).extend([lem_i[r['skey']], code_i[r['morph']], ei])
out = {'books': BOOKS, 'lemmas': lem, 'codes': codes, 'ents': ents,
       'verses': [[k[0] * 1000000 + k[1] * 1000 + k[2], texts.get(k, ''), w] for k, w in sorted(verses.items())]}
json.dump(out, open('frontends/browser.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out['verses']), 'verses', len(codes), 'codes', len(ents), 'entities', os.path.getsize('frontends/browser.json'), 'bytes')
