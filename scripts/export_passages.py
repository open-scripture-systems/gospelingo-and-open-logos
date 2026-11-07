"""Export preset passages with parsed morphology for the static highlighting page."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, filters

PRESETS = [('Mat.5.1-7.29', 'Sermon on the Mount'), ('Jhn.1.1-18', 'John 1:1 to 18'), ('Rom.12.1-21', 'Romans 12'),
           ('Php.2.1-11', 'Philippians 2:1 to 11')]
con = api.connect()
out = {'passages': []}
for spec, name in PRESETS:
    p = filters.passage(con, spec, [], ('BSB',))
    verses = []
    for v in p['verses']:
        words = []
        for w in v['words']:
            m = {k: w['morph'][k] for k in ('pos', 'tense', 'voice', 'mood', 'person', 'case', 'number', 'gender', 'code') if k in w['morph']}
            words.append([w['greek'].replace('¶', '').strip(), w['translit'], w['gloss'], w['renderings']['BSB'] or '', w['morph']['strongs'], w['morph']['lemma'], m])
        verses.append([v['ref'], words])
    out['passages'].append({'spec': spec, 'name': name, 'verses': verses})
dst = sys.argv[1] if len(sys.argv) > 1 else 'frontends/passages.json'
json.dump(out, open(dst, 'w'), ensure_ascii=False, separators=(',', ':'))
print(dst, os.path.getsize(dst))
