"""Export the demo lemmas to JSON for the static frontends (no server needed)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api

DEMO = [('G4637', [None]), ('G1343', [None, 'Mat']), ('G1342', [None, 'Mat'])]
V = ('BSB', 'ULT', 'UST', 'TAGNT')
con = api.connect()
out = {'versions': V, 'sources': api.sources(con), 'lemmas': {}}
for sk, scopes in DEMO:
    entry = {'lemma': api.lemma(con, sk), 'scopes': {}}
    for b in scopes:
        entry['scopes'][b or 'NT'] = {'wheel': api.wheel(con, sk, b, V), 'occ': api.concordance(con, sk, b, V)}
    out['lemmas'][sk] = entry
dst = sys.argv[1] if len(sys.argv) > 1 else 'frontends/demo-data.json'
os.makedirs(os.path.dirname(dst), exist_ok=True)
json.dump(out, open(dst, 'w'), ensure_ascii=False, separators=(',', ':'))
print(dst, os.path.getsize(dst), 'bytes')
