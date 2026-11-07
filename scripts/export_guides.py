"""Export exegetical guides for preset passages to frontends/guides.json."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, guide

PRESETS = [('Jhn.1.1-18', 'John 1:1 to 18'), ('Mat.6.9-13', 'The Lord’s Prayer, Matthew 6:9 to 13'),
           ('Php.2.5-11', 'Philippians 2:5 to 11'), ('Rom.3.21-26', 'Romans 3:21 to 26')]
con = api.connect()
out = []
for spec, name in PRESETS:
    g = guide.guide(con, spec)
    for v in g['verses']:
        for w in v['words']:
            w['greek'] = w['greek'].replace('¶', '').strip()
            w['morph'] = {k: w['morph'][k] for k in w['morph'] if k != 'pos' or True}
    g['name'] = name
    out.append(g)
json.dump(out, open('frontends/guides.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(os.path.getsize('frontends/guides.json'))
