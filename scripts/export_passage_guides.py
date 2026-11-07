"""Export Passage Guides for preset passages (open cross references, translation notes, people and places)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, passage

PRESETS = ['Jhn.1.1-18', 'Mat.5.1-12', 'Rom.8.28-39', 'Php.2.5-11', 'Eph.2.1-10', '1Co.13.1-13', 'Heb.11.1-6', 'Rev.21.1-7']
con = api.connect()
out = [passage.guide(con, s, xref_limit=8) for s in PRESETS]
json.dump(out, open('frontends/passage-guides.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), os.path.getsize('frontends/passage-guides.json'))
