"""Stream the Berean Bible tables (public domain, bereanbible.com) from xlsx to TSV with the stdlib only."""
import sys, zipfile, xml.etree.ElementTree as ET
NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
src, dst = sys.argv[1], sys.argv[2]
limit = int(sys.argv[3]) if len(sys.argv) > 3 else 0
z = zipfile.ZipFile(src)
strings = []
for ev, el in ET.iterparse(z.open('xl/sharedStrings.xml')):
    if el.tag == NS + 'si':
        strings.append(''.join(t.text or '' for t in el.iter(NS + 't')))
        el.clear()
def col(ref):
    n = 0
    for ch in ref:
        if ch.isalpha(): n = n * 26 + ord(ch) - 64
        else: break
    return n - 1
out = open(dst, 'w', encoding='utf8'); rows = 0
for ev, el in ET.iterparse(z.open('xl/worksheets/sheet5.xml')):
    if el.tag != NS + 'row': continue
    vals = {}
    for c in el.findall(NS + 'c'):
        v = c.find(NS + 'v'); t = c.get('t')
        if t == 'inlineStr':
            val = ''.join(x.text or '' for x in c.iter(NS + 't'))
        elif v is None: continue
        else: val = strings[int(v.text)] if t == 's' else v.text
        vals[col(c.get('r'))] = val.replace('\t', ' ').replace('\n', ' ')
    if vals:
        out.write('\t'.join(vals.get(i, '') for i in range(max(vals) + 1)) + '\n')
    el.clear(); rows += 1
    if limit and rows >= limit: break
out.close(); print(rows, 'rows')
