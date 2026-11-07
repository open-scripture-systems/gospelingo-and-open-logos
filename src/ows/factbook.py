"""Factbook: people, places and things from STEPBible TIPNR (CC BY 4.0), joined to every NT mention in TAGNT.

TIPNR gives each individual a unique id and lists every Strong's id it is named by (for example Jesus is G2424G,
Jerusalem is named by G2414 and G2419). TAGNT tags NT words with the same ids, so mentions are an exact join.
"""
import os, re

from .build import RAW

KINDS = {'PERSON': 'person', 'PLACE': 'place', 'OTHER': 'other'}
FIRST = re.compile(r'^([^@\t]+)@([^=\t]*)=([GH]\d{4}[A-Za-z]?)\t')
NAMED = re.compile('^\u2013 (?!Total)[^\t]*\t[^\t]*\t([GH]\\d{4}[A-Za-z]?)\u00ab')
COORD = re.compile(r'@(-?\d+\.\d+),(-?\d+\.\d+)')
TAG = re.compile(r'<[^>]+>')
NAME_AT = re.compile(r'([^@,+\t]+)@')


def _clean(s):
    return TAG.sub('', s or '').strip()


def parse_tipnr(path=None):
    path = path or os.path.join(RAW, 'tipnr', 'tipnr.txt')
    entities, cur, kind = [], None, None
    with open(path, encoding='utf8') as f:
        for line in f:
            if line.startswith('$=========='):
                k = line.strip('$= \t\n').split('(')[0].strip()
                kind = KINDS.get(k, 'other')
                continue
            m = FIRST.match(line)
            if m and kind:
                p = line.rstrip('\n').split('\t')
                cur = {'id': m.group(3), 'name': m.group(1).replace('_', ' ').strip(), 'range': m.group(2),
                       'kind': kind, 'desc': p[1].strip() if len(p) > 1 else '', 'ids': {m.group(3)},
                       'brief': '', 'short': '', 'lat': None, 'lon': None, 'parents': [], 'siblings': [],
                       'partners': [], 'children': []}
                if kind == 'person' and len(p) > 5:
                    cur['parents'] = [x.strip() for x in NAME_AT.findall(p[2])]
                    cur['siblings'] = [x.strip() for x in NAME_AT.findall(p[3])]
                    cur['partners'] = [x.strip().replace('_', ' ') for x in NAME_AT.findall(p[4])]
                    cur['children'] = [x.strip() for x in NAME_AT.findall(p[5])]
                c = COORD.search(line)
                if kind == 'place' and c:
                    cur['lat'], cur['lon'] = float(c.group(1)), float(c.group(2))
                entities.append(cur)
                continue
            if cur is None:
                continue
            n = NAMED.match(line)
            if n:
                cur['ids'].add(n.group(1))
            elif line.startswith('@Brief='):
                cur['brief'] = _clean(line[7:])
            elif line.startswith('@Short='):
                cur['short'] = _clean(line[7:])
    return entities


def load(con, path=None):
    ents = parse_tipnr(path)
    con.executescript('''
    DROP TABLE IF EXISTS entity; DROP TABLE IF EXISTS entity_name;
    CREATE TABLE entity (id TEXT PRIMARY KEY, kind TEXT, name TEXT, desc TEXT, brief TEXT, short TEXT, lat REAL, lon REAL,
      parents TEXT, siblings TEXT, partners TEXT, children TEXT);
    CREATE TABLE entity_name (entity_id TEXT, strongs TEXT);''')
    seen = set()
    for e in ents:
        if e['id'] in seen:
            continue
        seen.add(e['id'])
        con.execute('INSERT INTO entity VALUES (?,?,?,?,?,?,?,?,?,?,?,?)',
                    (e['id'], e['kind'], e['name'], e['desc'], e['brief'], e['short'], e['lat'], e['lon'],
                     '; '.join(e['parents']), '; '.join(e['siblings']), '; '.join(e['partners']), '; '.join(e['children'])))
        con.executemany('INSERT INTO entity_name VALUES (?,?)', [(e['id'], s) for s in sorted(e['ids'])])
    con.execute('CREATE INDEX en_s ON entity_name(strongs)')
    con.execute('CREATE INDEX w_strongs ON word(strongs)')
    return len(seen)


def mentions(con, entity_id):
    return con.execute('SELECT w.book, w.ch, w.vs, w.greek, w.strongs FROM word w JOIN entity_name n ON n.strongs = w.strongs '
                       'WHERE n.entity_id = ? ORDER BY w.id', (entity_id,)).fetchall()


def entry(con, entity_id):
    e = con.execute('SELECT * FROM entity WHERE id=?', (entity_id,)).fetchone()
    if not e:
        return None
    ms = mentions(con, entity_id)
    names = sorted({m['strongs'] for m in ms})
    by_book = {}
    for m in ms:
        by_book[m['book']] = by_book.get(m['book'], 0) + 1
    return dict(e, nt_mentions=len(ms), nt_names=names, by_book=by_book,
                refs=['%s %d:%d' % (m['book'], m['ch'], m['vs']) for m in ms])


def find(con, name, kind=None):
    q = 'SELECT id FROM entity WHERE name = ?' + (' AND kind = ?' if kind else '')
    return [r['id'] for r in con.execute(q, (name, kind) if kind else (name,))]
