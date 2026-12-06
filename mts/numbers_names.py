"""Numbers and names: does a draft verse keep the numbers and the names of its Greek, and add none? A part of the script role.

  python3 -I mts/numbers_names.py measure-names --raw data/raw --text data/bench-texts/jpnm.jsonl   # re-counts the sources in keyterms/ja-names.json

The checks are Aquilla's (genesis-ai-dev/aquilla, MIT, Frontier R&D), ported to Python from commit 07762a6 and read on 2026-12-05:
db/shared/bible-checks/greek-numbers.ts (which Greek words make a number: count words next to each other or joined by kai are one
number, a multiplier scales what comes before it, a word said twice is one number, "about" just before a number, a lone "one" that
is no count), number-match.ts (a number is found as digits in any script, a grouped number also by its groups, or by a word for each
of its parts), evaluate-pack-a.ts (N1 cardinals, N2 ordinals), evaluate-names.ts (P1 a name the Greek has is in the translation, P5 a
name the Greek does not have is not, and a name the next or the last verse has may stand here), name-match.ts and text-match.ts (in a
script written without spaces a name matches anywhere, and the longest form wins an overlap). Its data pack (CC BY, CC BY-SA) is not
used; nothing is copied from it.

Changed for MTS:
- Keyed by Strong's number as STEPBible TAGNT tags our Byzantine text, not by the SBLGNT lemmas of Aquilla's pack. The values are the
  standard Koine numerals, the same as Aquilla's table; each Strong's number was checked against TAGNT's own lemma on 2026-12-05.
- Japanese numbers: digits (any script, full width too), kanji numerals with 十 百 千 万 億, and kana counting words, instead of a word list
  from a language profile. Aquilla reads ordinals only where a text writes digits; Japanese writes 第三 and 三日目 with the same kanji, so
  ordinals are read too.
- Extra numbers are reported as well (Aquilla reports only missing ones): a number the draft writes that the Greek verse does not have.
- A name is a word that TAGNT marks as the name of a person (-P), a place (-L, -LI) or a people (-PG, -LG). Titles (-T: God, Lord,
  Christ, Son, Satan) are left to the key-term check. Each Japanese form comes from mts/keyterms/<language>-names.json, where every
  form names its source. Aquilla takes a project's agreed names instead; it also knows namesakes and implied subjects, which this does not.
Standard library only.
"""
import argparse, glob, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- the Greek

# Cardinal numbers by Strong's number: (value, the parts a translation may write word by word). From Aquilla's CARDINAL_LEMMAS.
CARDINALS = {
    'G1520': (1, [1]), 'G1417': (2, [2]), 'G5140': (3, [3]), 'G5064': (4, [4]), 'G4002': (5, [5]), 'G1803': (6, [6]),
    'G2033': (7, [7]), 'G3638': (8, [8]), 'G1767': (9, [9]), 'G1176': (10, [10]), 'G1733': (11, [11]), 'G1427': (12, [12]),
    'G1180': (14, [14]), 'G1178': (15, [15]), 'G1501': (20, [20]), 'G5144': (30, [30]), 'G5062': (40, [40]), 'G4004': (50, [50]),
    'G1835': (60, [60]), 'G1440': (70, [70]), 'G3589': (80, [80]), 'G1768': (90, [90]), 'G1540': (100, [100]),
    'G1250': (200, [2, 100]), 'G5145': (300, [3, 100]), 'G5071': (400, [4, 100]), 'G4001': (500, [5, 100]), 'G1812': (600, [6, 100]),
    'G5507': (1000, [1000]), 'G1367': (2000, [2, 1000]), 'G5153': (3000, [3, 1000]), 'G5070': (4000, [4, 1000]),
    'G4000': (5000, [5, 1000]), 'G2035': (7000, [7, 1000]), 'G3463': (10000, [10, 1000]),
}
# Nouns that multiply the number before them (twelve thousands, Rev 7:5). Alone they are vague ("myriads of angels"), so not a number.
MULTIPLIERS = {'G5505': (1000, [1000]), 'G3461': (10000, [10, 1000])}
# Ordinals. protos is left out, as in Aquilla: it ranks more often than it counts.
ORDINALS = {'G1208': 2, 'G5154': 3, 'G5067': 4, 'G3991': 5, 'G1623': 6, 'G1442': 7, 'G3590': 8, 'G1766': 9, 'G1182': 10,
            'G1734': 11, 'G1428': 12, 'G5065': 14, 'G4003': 15}
APPROXIMATE = {'G5613', 'G5616'}  # hos, hosei: "about" five thousand
APPROXIMATION_REACH = 3
JOINER = 'G2532'  # kai: forty and six years (John 2:20)
# A lone "one" glossed like this is no count ("God alone", "the first day of the week").
NOT_A_COUNT = re.compile(r'\b(?:alone|only|first|same|another|other|individual|single|unity|unison)\b', re.I)
# Words that are no number but say one: a translation may write the number (both, 二人とも; twice, 二度). Not in Aquilla; a short list
# written for MTS from TAGNT's glosses. A number they imply is never reported as added; they are not looked for.
IMPLIES = {'G0297': 2, 'G1364': 2, 'G5151': 3, 'G2034': 7, 'G1441': 70, 'G1333': 2, 'G5148': 3, 'G1366': 2, 'G5063': 40, 'G1541': 100}
NUMBER_STRONGS = set(CARDINALS) | set(MULTIPLIERS) | set(ORDINALS) | set(IMPLIES)


def _counts(w):
    return w['strong'] in CARDINALS or w['strong'] in MULTIPLIERS


def greek_numbers(words):
    """The numbers one verse states, from its TAGNT words in text order: [{'kind', 'value', 'parts', 'greek', 'approximate', 'indefinite'}]."""
    groups, cur = [], []
    for i, w in enumerate(words):
        if not _counts(w):
            continue
        joined = cur and (i == cur[-1][0] + 1 or (i == cur[-1][0] + 2 and words[i - 1]['strong'] == JOINER))
        if cur and not joined:
            groups.append(cur)
            cur = []
        cur.append((i, w))
    if cur:
        groups.append(cur)
    about = lambda i: any(words[j]['strong'] in APPROXIMATE for j in range(max(0, i - APPROXIMATION_REACH), i))
    out = []
    for g in groups:
        total, lead, base, parts, prev = 0, 1, False, [], None
        for _, w in g:
            if w['strong'] == prev:  # duo duo, "two by two", is one number said twice
                continue
            prev = w['strong']
            if w['strong'] in MULTIPLIERS:
                v, p = MULTIPLIERS[w['strong']]
                if total == 0:
                    lead *= v
                else:
                    total *= v
                parts += p
                continue
            v, p = CARDINALS[w['strong']]
            total, base = total + v, True
            parts += p
        if not base:
            continue
        lone = len(g) == 1 and g[0][1]['strong'] == 'G1520'
        if lone and NOT_A_COUNT.search('%s %s' % (g[0][1].get('sense', ''), g[0][1].get('gloss_in_context', ''))):
            continue
        out.append({'kind': 'cardinal', 'value': total * lead, 'parts': parts, 'greek': ' '.join(w['greek'] for _, w in g),
                    'approximate': about(g[0][0]), 'indefinite': lone})
    for i, w in enumerate(words):
        if w['strong'] in ORDINALS:
            out.append({'kind': 'ordinal', 'value': ORDINALS[w['strong']], 'parts': [ORDINALS[w['strong']]], 'greek': w['greek'],
                        'approximate': about(i), 'indefinite': False})
    return out


NAME_KINDS = {'P': 'person', 'L': 'place', 'LI': 'place', 'PG': 'people', 'LG': 'people'}


def greek_names(words):
    """The names one verse has, once each, in text order: [{'strong', 'lemma', 'english', 'kind', 'greek'}]."""
    out, seen = [], set()
    for w in words:
        kind = NAME_KINDS.get(w.get('morph', '').split('-')[-1]) if w.get('morph', '').count('-') >= 2 else None
        if kind and w['strong'] not in seen:
            seen.add(w['strong'])
            out.append({'strong': w['strong'], 'lemma': w['lemma'], 'english': w.get('sense', ''), 'kind': kind, 'greek': w['greek']})
    return out


# ---------------------------------------------------------------- the Japanese

KANJI_DIGITS = {'〇': 0, '零': 0, '一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}
KANJI_SMALL = {'十': 10, '百': 100, '千': 1000}
KANJI_BIG = {'万': 10 ** 4, '億': 10 ** 8}
SEPARATORS = ',，'
# Counting words in kana. Read for a number the Greek has; never reported as extra, since ひとり also means "alone".
KANA_COUNTS = {'ひとつ': 1, 'ふたつ': 2, 'みっつ': 3, 'よっつ': 4, 'いつつ': 5, 'むっつ': 6, 'ななつ': 7, 'やっつ': 8, 'ここのつ': 9,
               'ひとり': 1, 'ふたり': 2}
# Words whose numeral is no number. A short list written for MTS; a speaker should check it. "One" is never reported as extra anyway
# (唯一, 一緒, 一度), so only other numerals are listed.
NOT_A_NUMBER = ['百人隊長', '千人隊長', '十字架', '十字', '十分', '二度と', '万が一', '万物', '万民', '万国', '万事', '万人', '万有', '万一',
                '千差万別', '八百万', '万軍', '百姓', '三位一体', '四方八方', '二心']


def _decimal(ch):
    try:
        return unicodedata.decimal(ch)
    except (TypeError, ValueError):
        return None


def _digit(ch):
    return KANJI_DIGITS[ch] if ch in KANJI_DIGITS else _decimal(ch)


def _value(run):
    """百五十三 is 153, 十四万四千 is 144000, 46 is 46, 4万 is 40000."""
    total = section = cur = 0
    seen = False
    for ch in run:
        d = _digit(ch)
        if d is not None:
            cur, seen = cur * 10 + d, True
        elif ch in KANJI_SMALL:
            section += (cur if seen else 1) * KANJI_SMALL[ch]
            cur, seen = 0, False
        elif ch in KANJI_BIG:
            total += (section + cur or 1) * KANJI_BIG[ch]
            section = cur = 0
            seen = False
    return total + section + cur


def _is_numeral(ch):
    return _digit(ch) is not None or ch in KANJI_SMALL or ch in KANJI_BIG


def _runs(text):
    """The numerals of the text in runs. Two kanji digits side by side are two numbers (二三日, two or three days); a separator joins
    decimal digits only (144,000)."""
    i = 0
    while i < len(text):
        if not _is_numeral(text[i]):
            i += 1
            continue
        j = i + 1
        while j < len(text):
            ch, before = text[j], text[j - 1]
            if ch in KANJI_DIGITS and before in KANJI_DIGITS:
                break
            if _is_numeral(ch) or (ch in SEPARATORS and j + 1 < len(text) and _decimal(text[j + 1]) is not None and _decimal(before) is not None):
                j += 1
                continue
            break
        yield text[i:j]
        i = j


def japanese_numbers(text, groups=True):
    """Every number written with digits or kanji: [(value, words)]. A digit number with separators (144,000) also gives its groups,
    as in Aquilla, so a reading the text supports is never missed; groups=False leaves them out (for numbers the Greek lacks)."""
    out = []
    for run in _runs(text):
        parts = re.split('[%s]' % SEPARATORS, run)
        out.append((_value(''.join(parts)), run))
        if groups and len(parts) > 1:
            out += [(_value(g), run) for g in parts]
    return out


def values_in(text):
    return {v for v, _ in japanese_numbers(text)} | {v for k, v in KANA_COUNTS.items() if k in text}


def writes_number(text, fact):
    """The draft writes the value, or (for a number of several parts) each of its parts."""
    have = values_in(text)
    return fact['value'] in have or (len(fact['parts']) > 1 and all(p in have for p in fact['parts']))


def masked(text, hide=()):
    """The text without bracketed words (the draft says that they are added), without the given words, and without NOT_A_NUMBER."""
    text = re.sub(r'[\[［][^\]］]*[\]］]', '・', text or '')
    for w in sorted(set(hide) | set(NOT_A_NUMBER), key=len, reverse=True):
        if w:
            text = text.replace(w, '・')
    return text


def extra_numbers(text, facts, implied=()):
    """Numbers the draft writes that the Greek verse does not have. One is never extra (a, alone, once)."""
    allowed = {f['value'] for f in facts} | {p for f in facts for p in f['parts']} | set(implied)
    return [(v, words) for v, words in japanese_numbers(text, groups=False) if v not in allowed and v != 1]


# ---------------------------------------------------------------- names

def load_names(language):
    """{Strong's: entry} from mts/keyterms/<language>-names.json, or {} when the language has none."""
    path = os.path.join(HERE, 'keyterms', '%s-names.json' % language)
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8') as f:
        return {n['strong']: n for n in json.load(f)['names']}


def _kata(ch):
    return 'ァ' <= ch <= 'ヺ' or ch in 'ーヽヾ' or 'ㇰ' <= ch <= 'ㇿ'


def form_spans(text, form):
    """Where a form stands. In an unspaced script it may stand anywhere, but a katakana form is no name inside a longer katakana word."""
    out, i = [], text.find(form)
    while i >= 0:
        end = i + len(form)
        if not (_kata(form[0]) and i > 0 and _kata(text[i - 1])) and not (_kata(form[-1]) and end < len(text) and _kata(text[end])):
            out.append((i, end))
        i = text.find(form, i + 1)
    return out


def name_hits(text, table):
    """Every listed name form in the text, each place once (the longest form wins): [(form, {Strong's numbers it is a form of})]."""
    by_form = {}
    for s, n in table.items():
        for f in n['forms']:
            by_form.setdefault(f, set()).add(s)
    taken, out = [], []
    for f in sorted(by_form, key=len, reverse=True):
        for a, b in form_spans(text, f):
            if not any(a < y and x < b for x, y in taken):
                taken.append((a, b))
                out.append((a, f, by_form[f]))
    return [(f, s) for _, f, s in sorted(out)]


# ---------------------------------------------------------------- one verse

def verse_findings(words, draft, table, near=()):
    """Findings for one verse, in the shape of the script role (without id, ref and severity), and the counts.
    words: its TAGNT words in text order; draft: the draft verse (text, term_map); table: load_names(); near: the Strong's numbers
    of the verse before and after, whose names may stand here."""
    text = re.sub(r'[\[\]［］]', '', draft.get('text', ''))
    out = []
    facts = greek_numbers(words)
    found = 0
    for f in facts:
        if writes_number(text, f):
            found += 1
            continue
        how = ', about' if f['approximate'] else ', may mean "a", not a count' if f['indefinite'] else ''
        out.append({'category': 'number', 'draft_words': '', 'rule': 'P6',
                    'problem': 'the Greek has the %s %d (%s%s); the draft does not write it' % (f['kind'], f['value'], f['greek'], how),
                    'evidence': 'TAGNT Strong\'s numbers, number table after Aquilla greek-numbers.ts'})
    hide = [x for m in draft.get('term_map', []) if m['strong'] not in NUMBER_STRONGS for x in m['words_in_draft']]
    for v, w in extra_numbers(masked(draft.get('text', ''), hide), facts, [IMPLIES[x['strong']] for x in words if x['strong'] in IMPLIES]):
        out.append({'category': 'number', 'draft_words': w, 'rule': 'P6',
                    'problem': 'the draft writes %d, which the Greek of this verse does not have' % v,
                    'evidence': 'TAGNT: %s' % (', '.join('%s %d' % (f['kind'], f['value']) for f in facts) or 'no number in this verse')})
    names = greek_names(words)
    named = 0
    for n in names:
        entry = table.get(n['strong'])
        if not entry:
            out.append({'category': 'name', 'draft_words': '', 'rule': 'P7', 'evidence': 'TAGNT %s, %s' % (n['strong'], n['kind']),
                        'problem': '%s (%s) has no sourced Japanese form yet, so the script could not look for it' % (n['english'], n['greek'])})
            continue
        if any(form_spans(text, f) for f in entry['forms']):
            named += 1
            continue
        out.append({'category': 'name', 'draft_words': '', 'rule': 'P7', 'evidence': 'TAGNT %s; forms: %s' % (n['strong'], entry['source']),
                    'problem': 'the Greek names %s (%s); the draft has none of %s' % (n['english'], n['greek'], '、'.join(entry['forms']))})
    here = {n['strong'] for n in names} | set(near)
    for form, strongs in name_hits(masked(draft.get('text', '')), table):
        if not strongs & here:
            out.append({'category': 'name', 'draft_words': form, 'rule': 'P7',
                        'problem': 'the draft names %s, whom the Greek of this verse and the verses next to it does not name' % table[sorted(strongs)[0]]['english'],
                        'evidence': 'TAGNT names here: %s' % (', '.join(n['english'] for n in names) or 'none')})
    return out, {'numbers_in_greek': len(facts), 'numbers_found_in_draft': found, 'names_in_greek': len(names), 'names_found_in_draft': named}


# ---------------------------------------------------------------- the sources of the name forms

def measure_names(raw_dir, text_path, table=None):
    """For each entry, in how many verses that TAGNT's Byzantine words name it the open text has each form: {strong: {form: (hits, verses, first)}}."""
    table = table or load_names('ja')
    with open(text_path, encoding='utf-8') as f:
        text = {x['ref']: x['text'] for x in map(json.loads, f)}
    refs = {s: set() for s in table}
    for path in sorted(glob.glob(os.path.join(raw_dir, 'tagnt-*.txt'))):
        with open(path, encoding='utf-8-sig') as f:
            for line in f:
                m = re.match(r'^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)#\d+=\S+\t', line)
                if not m:
                    continue
                p = line.split('\t')
                g = re.match(r'G(\d+)', p[3])
                if g and 'Byz' in p[5] and 'G%04d' % int(g.group(1)) in refs:
                    refs['G%04d' % int(g.group(1))].add('%s.%s.%s' % m.groups())
    out = {}
    for s, n in table.items():
        have = sorted(r for r in refs[s] if r in text)
        out[s] = {f: (sum(1 for r in have if form_spans(text[r], f)), len(have), next((r for r in have if form_spans(text[r], f)), ''))
                  for f in n['forms']}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    m = sub.add_parser('measure-names', help='count each name form in an open text, where TAGNT has the name')
    m.add_argument('--raw', default=os.path.join(os.path.dirname(HERE), 'data', 'raw'))
    m.add_argument('--text', default=os.path.join(os.path.dirname(HERE), 'data', 'bench-texts', 'jpnm.jsonl'))
    a = ap.parse_args(argv)
    table = load_names('ja')
    for s, forms in measure_names(a.raw, a.text, table).items():
        for f, (hit, n, first) in forms.items():
            print('%s %s %s: in %d of %d verses (first %s)' % (s, table[s]['english'], f, hit, n, first or '-'))


if __name__ == '__main__':
    sys.exit(main())
