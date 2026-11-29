"""MTS stage (a) and (b): source text, textual variants and the source meaning layer, as JSON.

Built from STEPBible TAGNT (CC BY 4.0, Tyndale House, https://STEPBible.github.io/STEPBible-Data) plus two files
in this folder: checkpoints.json (curated) and context_notes.json (built by build_context_notes.py from
unfoldingWord Translation Notes and Translation Words, CC BY-SA 4.0, and MACULA Greek, CC BY 4.0, with OSS notes
only where those do not cover a point). Output that includes context notes is shared under CC BY-SA 4.0.
Standard library only.

Every field carries an origin:
  auto         read or computed from TAGNT by this script
  curated      from a curated file in this folder (written by a model or a person, listed for review)
  sourced      copied or restated from a named open source (each note carries source, source_id, license)
  model-draft  written by a model; never final until a human approves it
  human        approved by a named human reviewer (always empty when this script runs)

Usage:
  python3 -I mts/meaning.py Mrk.1.1-15 [--raw DIR] [--out FILE]
  python3 -I mts/meaning.py Jhn.1.1-18 --base Byz

The raw directory defaults to $MTS_TAGNT_DIR, then <repo>/data/raw (filled by scripts/fetch_data.sh).
"""
import argparse, glob, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

BOOKS = ['Mat', 'Mrk', 'Luk', 'Jhn', 'Act', 'Rom', '1Co', '2Co', 'Gal', 'Eph', 'Php', 'Col', '1Th', '2Th',
         '1Ti', '2Ti', 'Tit', 'Phm', 'Heb', 'Jas', '1Pe', '2Pe', '1Jn', '2Jn', '3Jn', 'Jud', 'Rev']
EDITIONS = ['NA28', 'NA27', 'Tyn', 'SBL', 'WH', 'Treg', 'TR', 'Byz']
REF_RE = re.compile(r'^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)#(\d+)=(\S+)')
PASSAGE_RE = re.compile(r'^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)(?:-(?:(\d+)\.)?(\d+))?$')
CLAUSE_END = ('.', '·', ';', ';', '·')  # full stop, Greek raised dot, Greek question mark

SOURCE_NOTE = ('Greek text, editions, glosses and grammar: STEPBible TAGNT, Tyndale House Cambridge, CC BY 4.0, '
               'https://STEPBible.github.io/STEPBible-Data')

PROVENANCE_KEY = {
    'auto': 'read or computed from TAGNT by mts/meaning.py',
    'curated': 'from mts/checkpoints.json or an OSS note in mts/oss_notes.json; written by a model or a person, needs human review',
    'sourced': 'a context note from unfoldingWord Translation Notes or Translation Words (CC BY-SA 4.0) or MACULA Greek (CC BY 4.0); source, source_id and license are on the note',
    'model-draft': 'written by a model; not final until a human approves it',
    'human': 'approved by a named human reviewer',
}


# ---------------------------------------------------------------- references

def parse_passage(text):
    """'Mrk.1.1-15' -> ('Mrk', (1, 1), (1, 15)); 'Jhn.1.1' -> one verse; 'Mat.4.23-5.2' crosses chapters."""
    m = PASSAGE_RE.match(text.strip())
    if not m or m.group(1) not in BOOKS:
        raise ValueError('passage must look like Mrk.1.1-15 or Mat.4.23-5.2, with a TAGNT book code: %r' % text)
    book, ch, vs = m.group(1), int(m.group(2)), int(m.group(3))
    end_ch = int(m.group(4)) if m.group(4) else ch
    end_vs = int(m.group(5)) if m.group(5) else vs
    if (end_ch, end_vs) < (ch, vs):
        raise ValueError('passage end is before its start: %r' % text)
    return book, (ch, vs), (end_ch, end_vs)


def in_range(ch, vs, start, end):
    return start <= (ch, vs) <= end


# ---------------------------------------------------------------- grammar

PARTS = {'V': 'verb', 'N': 'noun', 'A': 'adjective', 'T': 'article', 'P': 'personal pronoun', 'R': 'relative pronoun',
         'D': 'demonstrative pronoun', 'C': 'reciprocal pronoun', 'F': 'reflexive pronoun', 'I': 'interrogative pronoun',
         'K': 'correlative pronoun', 'Q': 'correlative pronoun', 'S': 'possessive adjective', 'X': 'indefinite pronoun',
         'CONJ': 'conjunction', 'PREP': 'preposition', 'ADV': 'adverb', 'PRT': 'particle', 'INJ': 'interjection',
         'HEB': 'Hebrew word', 'ARAM': 'Aramaic word', 'COND': 'conditional'}
TENSE = {'P': 'present', 'I': 'imperfect', 'F': 'future', 'A': 'aorist', 'R': 'perfect', 'L': 'pluperfect'}
VOICE = {'A': 'active', 'M': 'middle', 'P': 'passive', 'E': 'middle or passive', 'D': 'middle deponent',
         'O': 'passive deponent', 'N': 'middle or passive deponent', 'Q': 'impersonal active', 'X': 'no voice'}
MOOD = {'I': 'indicative', 'S': 'subjunctive', 'O': 'optative', 'M': 'imperative', 'N': 'infinitive', 'P': 'participle'}
CASE = {'N': 'nominative', 'G': 'genitive', 'D': 'dative', 'A': 'accusative', 'V': 'vocative'}
NUMBER = {'S': 'singular', 'P': 'plural'}
GENDER = {'M': 'masculine', 'F': 'feminine', 'N': 'neuter'}
PERSON = {'1': 'first person', '2': 'second person', '3': 'third person'}
SUFFIX = {'N': 'negative', 'I': 'interrogative', 'C': 'comparative', 'S': 'superlative', 'K': 'crasis',
          'ATT': 'Attic form'}
PROPER = {'P': 'name of a person', 'L': 'name of a place', 'T': 'title', 'G': 'name of a people group',
          'LG': 'place or people group', 'PG': 'name of a person or group', 'C': 'contracted form', 'ATT': 'Attic form',
          'S': 'superlative', 'K': 'crasis'}


def _cng(code):
    """'GSM' -> genitive singular masculine (case-number-gender). Leading person digit allowed for pronouns."""
    out = []
    if code[:1] in PERSON:
        out.append(PERSON[code[0]])
        code = code[1:]
    for ch, table in zip(code, (CASE, NUMBER, GENDER)):
        if ch in table:
            out.append(table[ch])
    return out


def describe_morph(morph):
    """Robinson-style TAGNT morphology -> plain English, e.g. V-AAI-3P -> 'verb, aorist active indicative, third person plural'."""
    morph = (morph or '').strip()
    if not morph:
        return ''
    if '+' in morph:  # crasis such as P-1DS + CONJ
        return ' + '.join(describe_morph(m) for m in morph.split('+'))
    parts = morph.split('-')
    head = parts[0]
    words = [PARTS.get(head, head)]
    rest = parts[1:]
    if head == 'V' and rest:
        tvm = re.sub(r'^2', '', rest[0])  # 2nd aorist marker
        if len(tvm) >= 3:
            words.append('%s %s %s' % (TENSE.get(tvm[0], tvm[0]), VOICE.get(tvm[1], tvm[1]), MOOD.get(tvm[2], tvm[2])))
        mood = tvm[2:3]
        if len(rest) > 1:
            r = rest[1]
            if mood == 'P' or (r and r[0] in CASE):
                words.append(' '.join(_cng(r)))
            elif r[:1] in PERSON:
                words.append('%s %s' % (PERSON[r[0]], NUMBER.get(r[1:2], '')))
    elif head in ('CONJ', 'PREP', 'ADV', 'PRT', 'INJ', 'COND') and rest:
        words.extend(SUFFIX.get(r, r) for r in rest)
    elif rest:
        if rest[0] and (rest[0][0] in CASE or rest[0][0] in PERSON):
            words.append(' '.join(_cng(rest[0])))
        for extra in rest[1:]:
            if head == 'A' and extra == 'C':  # on adjectives -C is the comparative, not a contracted form
                words.append('comparative')
            elif extra in PROPER:
                words.append(PROPER[extra])
    return ', '.join(w.strip() for w in words if w.strip())


# ---------------------------------------------------------------- TAGNT

def strong_key(s):
    m = re.match(r'G(\d+)', s or '')
    return 'G%04d' % int(m.group(1)) if m else ''


def nfc(x):
    return unicodedata.normalize('NFC', x or '')


def tagnt_files(raw_dir):
    files = sorted(glob.glob(os.path.join(raw_dir, 'tagnt-*.txt')))
    if not files:
        raise FileNotFoundError('no tagnt-*.txt in %s; run scripts/fetch_data.sh or pass --raw' % raw_dir)
    return files


ALT_RE = re.compile(r'^(.*?)\s*\(\w=([^)]*)\)\s*(.*?)\s+-\s+(G\d+\w*)=(\S+)\s+in:\s*(\S+)\s*$')


def parse_alternatives(text):
    """TAGNT's alternative-reading column, e.g. 'Ὡς (t=Hōs) As - G5613=PRT in: TR+Byz', several joined by ' ¦ '."""
    out = []
    for part in (text or '').split('¦'):
        m = ALT_RE.match(part.strip())
        if m:
            out.append({'greek': nfc(m.group(1).strip()), 'translit': m.group(2).strip(), 'gloss': m.group(3).strip(),
                        'strong': strong_key(m.group(4)), 'morph': m.group(5).strip(),
                        'editions': [e for e in m.group(6).split('+') if e in EDITIONS]})
    return out


def read_words(raw_dir, book, start, end):
    """Every TAGNT word (all editions) in the passage, in verse and word order."""
    words, lemmas = [], {}
    for path in tagnt_files(raw_dir):
        with open(path, encoding='utf-8-sig') as f:
            for line in f:
                m = REF_RE.match(line)
                if not m or m.group(1) != book:
                    continue
                ch, vs = int(m.group(2)), int(m.group(3))
                p = line.rstrip('\n').split('\t') + [''] * 14
                if not in_range(ch, vs, start, end):
                    sk = strong_key(p[3].partition('=')[0])
                    if sk and sk not in lemmas and '=' in p[4]:
                        lemmas[sk] = p[4].partition('=')
                    continue
                strongs, _, morph = p[3].partition('=')
                morph = re.sub(r'\s*G\d+\w*=', ' ', morph).strip()  # crasis: 'P-1DS + G2532=CONJ'
                lemma, _, lemma_gloss = p[4].partition('=')
                gm = re.match(r'(.*?)\s*\((.*)\)\s*$', p[1])
                greek, translit = (gm.group(1), gm.group(2)) if gm else (p[1], '')
                # '+'-joined editions; a '»N' or '«N' suffix gives the word's position in that edition where word order
                # differs. Only the editions in EDITIONS count (TAGNT also writes a 'KJV' token on some words).
                # The number is a displacement in words: '»2' forward by two words, '«4' back by four (TAGNT header).
                eds, order, shift = [], {}, {}
                for e in p[5].strip().split('+'):
                    name, arrow, pos = re.match(r'([^»«]*)([»«]?)(.*)', e.strip()).groups()
                    if name in EDITIONS and name not in eds:
                        eds.append(name)
                        if pos:
                            order[name] = pos
                            if pos.isdigit():
                                shift[name] = int(pos) if arrow == '»' else -int(pos)
                if len(shift) == len(eds) and len(set(shift.values())) == 1:
                    shift = {}  # the same mark on every edition is not a difference between editions
                words.append({
                    'ref': '%s.%d.%d' % (book, ch, vs), 'ch': ch, 'vs': vs, 'n': int(m.group(4)),
                    'word_type': m.group(5), 'greek': nfc(greek.strip()), 'translit': translit.strip(),
                    'tagnt_gloss': p[2].strip(), 'strong': strong_key(strongs), 'strongs_raw': strongs.strip(),
                    'morph': morph.strip(), 'lemma': nfc(lemma.strip()), 'lemma_gloss': lemma_gloss.strip(),
                    'editions': eds, 'edition_order': order, 'edition_shift': shift, 'alt_reading': nfc(p[6].strip()), 'spelling_variants': nfc(p[7].strip()),
                    'alternatives': parse_alternatives(p[6]), 'note': p[13].strip(),
                })
                if words[-1]['strong'] and words[-1]['strong'] not in lemmas:
                    lemmas[words[-1]['strong']] = (lemma, '=', lemma_gloss)
    for w in words:  # TAGNT gives no lemma for an alternative reading; take it from the same Strong's number
        for a in w['alternatives']:
            lem = lemmas.get(a['strong'])
            a['lemma'], a['lemma_gloss'] = (nfc(lem[0].strip()), lem[2].strip()) if lem else ('', '')
    words.sort(key=lambda w: (w['ch'], w['vs'], w['n']))
    return words


def reading_in(w, edition):
    """The word as it stands in one edition: the TAGNT word itself, its alternative reading for that edition (a
    copy carrying the alternative's form, gloss, Strong's number and grammar), or None when the edition lacks it."""
    if edition in w['editions']:
        return w
    for a in w.get('alternatives', []):
        if edition in a['editions']:
            alt = dict(w, greek=a['greek'], translit=a['translit'], tagnt_gloss=a['gloss'], strong=a['strong'],
                       morph=a['morph'], lemma=a['lemma'], lemma_gloss=a['lemma_gloss'], editions=a['editions'],
                       from_alternative_reading=True)
            return alt
    return None


def edition_words(verse_words, edition):
    """The words of one edition in that edition's own order.

    Words an edition reads differently come from TAGNT's alternative-reading column (reading_in). TAGNT lists words
    in one line order and marks each word an edition places elsewhere with a displacement ('»2' later, '«4'
    earlier). Measured on 2026-11-28 against printed texts for every verse of Mark, Luke and John whose words
    match: a word marked »N passes N words, one marked «N passes N-1 words, words moved to the same place keep
    their TAGNT order, and a mark that is the same on every edition is ignored (it is not a difference between
    editions: Mark 1:13 'forty days' carries »1 on all eight, yet SBLGNT has τεσσεράκοντα ἡμέρας). With that rule
    the SBL order matches SBLGNT in 2,230 of 2,231 such verses and the Byz order matches Robinson-Pierpont 2005 in
    2,181 of 2,213; most misses have several neighbouring words moving at once. So for --base Byz, base_order()
    uses the Robinson-Pierpont order itself wherever the words match, and every verse says how its order was found.
    """
    ws = [r for r in (reading_in(w, edition) for w in verse_words) if r is not None]
    def key(item):
        i, w = item
        d = w.get('edition_shift', {}).get(edition, 0)
        return (i + d + (d < 0), (d > 0) - (d < 0), i)
    return [w for _, w in sorted(enumerate(ws), key=key)]


# Robinson-Pierpont 2005, the edition TAGNT's 'Byz' is based on (TAGNT header), public domain,
# https://github.com/byztxt/byzantine-majority-text (editions/rp2005/csv/accented/no-variants), fetched by
# scripts/fetch_data.sh into data/raw/byz-rp2005. Used only to order the words of a --base Byz text.
RP_BOOK = dict(zip(BOOKS, ['MAT', 'MAR', 'LUK', 'JOH', 'ACT', 'ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH',
                           '2TH', '1TI', '2TI', 'TIT', 'PHM', 'HEB', 'JAM', '1PE', '2PE', '1JO', '2JO', '3JO', 'JUD',
                           'REV']))
RP_NAME = 'Robinson-Pierpont 2005 Byzantine text (public domain)'


def bare(form):
    """Accent-, breathing- and punctuation-free lower-case form, final sigma folded, for matching word to word."""
    s = ''.join(c for c in unicodedata.normalize('NFD', form) if not unicodedata.combining(c))
    return re.sub(r'[^\w]', '', s).lower().replace('ς', 'σ')


def read_rp2005(raw_dir, book):
    """{(chapter, verse): [bare word, ...]} from data/raw/byz-rp2005/<BOOK>.csv, or {} when the file is absent."""
    import csv
    path = os.path.join(raw_dir, 'byz-rp2005', '%s.csv' % RP_BOOK.get(book, ''))
    if not os.path.exists(path):
        return {}
    out = {}
    with open(path, encoding='utf-8') as f:
        for r in csv.DictReader(f):
            out[(int(r['chapter']), int(r['verse']))] = [t for t in (bare(x) for x in r['text'].split()) if t]
    return out


def order_like(words, reference):
    """Reorder TAGNT words to follow a reference list of bare forms of the same words.

    Returns (ordered words, spelling pairs) or (None, []) when the words are not the same. Forms that differ only in
    spelling (TAGNT and the printed text disagree on, say, εὐθὺς and εὐθέως, or τεσσεράκοντα and τεσσαράκοντα) are
    paired in order when the counts agree and the forms are close (difflib ratio at least 0.6); each pair is reported
    so a person can see it."""
    import difflib
    from collections import Counter
    mine = [bare(w['greek']) for w in words]
    extra_m, extra_r = Counter(mine) - Counter(reference), Counter(reference) - Counter(mine)
    if sum(extra_m.values()) != sum(extra_r.values()):
        return None, []
    left_m = [f for f in mine if extra_m[f] and not extra_m.subtract([f])]
    left_r = [f for f in reference if extra_r[f] and not extra_r.subtract([f])]
    pairs = list(zip(left_m, left_r))
    if any(difflib.SequenceMatcher(None, a, b).ratio() < 0.6 for a, b in pairs):
        return None, []
    swap = {b: a for a, b in pairs}  # reference spelling -> TAGNT spelling
    left, out = list(words), []
    for form in reference:
        want = swap.pop(form, form)
        i = next(i for i, w in enumerate(left) if bare(w['greek']) == want)
        out.append(left.pop(i))
    return out, [{'tagnt': a, 'rp2005': b} for a, b in pairs]


def base_order(verse_words, base, rp_verse):
    """(words of the base edition in its order, how that order was found)."""
    words = edition_words(verse_words, base)
    moved = any(base in w.get('edition_shift', {}) for w in verse_words)
    if base == 'Byz' and rp_verse:
        rp, spelling = order_like(words, rp_verse)
        if rp is not None:
            how = {'method': 'follows the word order of the %s' % RP_NAME, 'checked': True, 'origin': 'auto'}
            if spelling:
                how['spelling_differences'] = spelling
            return rp, how
        from collections import Counter
        mine, theirs = Counter(bare(w['greek']) for w in words), Counter(rp_verse)
        how = ('TAGNT displacement marks applied; the words differ from the %s, so the order could not be checked '
               'against it' % RP_NAME)
        return words, {'method': how, 'checked': False, 'origin': 'auto',
                       'forms_only_in_tagnt': sorted((mine - theirs).elements()),
                       'forms_only_in_rp2005': sorted((theirs - mine).elements())}
    if moved:
        return words, {'method': 'TAGNT displacement marks applied for %s; not checked against a printed text' % base,
                       'checked': False, 'origin': 'auto'}
    return words, {'method': 'TAGNT line order; TAGNT marks no displacement for %s in this verse' % base,
                   'checked': None, 'origin': 'auto'}


# ---------------------------------------------------------------- curated data

def load_json(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return json.load(f)


def checkpoints_for(ref, verse_words, checkpoints):
    """Which creed and cross checkpoints touch this verse, and why (auto trigger over a curated list)."""
    strongs = {w['strong'] for w in verse_words}
    morph_tags = {w['morph'].rsplit('-', 1)[-1] for w in verse_words if '-' in w['morph']}
    hits = []
    for cp in checkpoints['checkpoints']:
        t = cp.get('triggers', {})
        why = []
        if ref in t.get('refs', []):
            why.append('verse listed for this checkpoint')
        found = sorted(strongs & set(t.get('strongs', [])))
        if found:
            why.append('word(s) ' + ', '.join(found))
        for group in t.get('strongs_all', []):
            if set(group) <= strongs:
                why.append('words together ' + '+'.join(group))
        tags = sorted(morph_tags & set(t.get('morph_tags', [])))
        if tags:
            why.append('proper noun tag(s) ' + ', '.join(tags))
        if t.get('always'):
            why.append('applies to every verse')
        if why:
            hits.append({'id': cp['id'], 'name': cp['name'], 'question': cp['question'],
                         'why_triggered': '; '.join(why), 'origin': 'auto'})
    return hits


def notes_for(ref, verse_words, notes):
    """Context notes for one verse from mts/context_notes.json (built by build_context_notes.py). Each note keeps
    its source, source id and licence; sourced notes are 'sourced', OSS notes are 'curated'."""
    out = []
    for n in notes['by_ref'].get(ref, []):
        e = {'about': n.get('about', ''), 'note': n['note'], 'source': n['source'], 'source_id': n['source_id'],
             'license': n['license'], 'origin': 'curated' if n['source'] == 'OSS note, not sourced' else 'sourced',
             'status': 'unreviewed'}
        if n.get('source_url'):
            e['source_url'] = n['source_url']
        if n.get('xref_check'):
            e['xref_check'] = n['xref_check']
        out.append(e)
    return out


# ---------------------------------------------------------------- build

def variant_entry(w, base):
    missing = [e for e in EDITIONS if e not in w['editions']]
    v = {'n': w['n'], 'greek': w['greek'], 'gloss': w['tagnt_gloss'], 'in_base': base in w['editions'],
         'editions': w['editions'], 'missing_from': missing, 'origin': 'auto'}
    if w['alt_reading']:
        v['alternative_reading'] = w['alt_reading']
    if w['edition_order']:
        v['word_order_by_edition'] = w['edition_order']
    return v


def word_entry(w):
    return {'n': w['n'], 'greek': w['greek'], 'translit': w['translit'], 'lemma': w['lemma'], 'strong': w['strong'],
            'sense': w['lemma_gloss'], 'gloss_in_context': w['tagnt_gloss'], 'morph': w['morph'],
            'grammar': describe_morph(w['morph']), 'origin': 'auto'}


def split_clauses(ref, words):
    clauses, cur = [], []
    for w in words:
        cur.append(w)
        if w['greek'].rstrip().endswith(CLAUSE_END):
            clauses.append(cur)
            cur = []
    if cur:
        clauses.append(cur)
    return [{'id': '%s.c%d' % (ref, i + 1), 'greek': ' '.join(w['greek'] for w in c),
             'tagnt_gloss': ' '.join(w['tagnt_gloss'] for w in c), 'words': [word_entry(w) for w in c],
             'origin': 'auto'} for i, c in enumerate(clauses)]


def build(passage, raw_dir=None, base='NA28'):
    if base not in EDITIONS:
        raise ValueError('base must be one of %s' % ', '.join(EDITIONS))
    raw_dir = raw_dir or os.environ.get('MTS_TAGNT_DIR') or os.path.join(ROOT, 'data', 'raw')
    book, start, end = parse_passage(passage)
    words = read_words(raw_dir, book, start, end)
    if not words:
        raise LookupError('no TAGNT words for %s in %s' % (passage, raw_dir))
    checkpoints, notes = load_json('checkpoints.json'), load_json('context_notes.json')
    verses, order = {}, []
    for w in words:
        if w['ref'] not in verses:
            verses[w['ref']] = []
            order.append(w['ref'])
        verses[w['ref']].append(w)
    rp = read_rp2005(raw_dir, book) if base == 'Byz' else {}
    out = []
    for ref in order:
        vw = verses[ref]
        base_words, how = base_order(vw, base, rp.get((vw[0]['ch'], vw[0]['vs'])))
        out.append({
            'ref': ref,
            'stage_a': {
                'base_text': ' '.join(w['greek'] for w in base_words),
                'word_order': how,
                'variants': [variant_entry(w, base) for w in vw
                             if set(EDITIONS) - set(w['editions']) or w['alt_reading'] or w['edition_order']],
                'origin': 'auto',
            },
            'stage_b': {
                'clauses': split_clauses(ref, base_words),
                'context_notes': notes_for(ref, base_words, notes),
                'checkpoints': checkpoints_for(ref, base_words, checkpoints),
            },
            'human_review': {'status': 'pending', 'reviewer': None, 'origin': 'human'},
        })
    return {
        'mts_version': 'pilot-0.1',
        'stage': 'a+b: source text, variants, source meaning layer',
        'label': 'DRAFT, NOT SCRIPTURE. A study layer for translators and reviewers.',
        'passage': passage,
        'base_text': ('%s, as tagged in STEPBible TAGNT. Readings of the other editions are listed under variants. Words are in '
                      'the order of %s: where TAGNT marks a word as displaced in that edition, the displacement is applied; '
                      'for the Byzantine text the order follows the Robinson-Pierpont 2005 text where its words match. '
                      'Each verse says how its order was found (stage_a.word_order), and every edition\'s displacements '
                      'stay listed under variants (word_order_by_edition).' % (base, base)),
        'source': SOURCE_NOTE,
        'context_notes_license': ('Context notes are a modified derivative of unfoldingWord Translation Notes and '
                                  'Translation Words (CC BY-SA 4.0; the original work by unfoldingWord is available from '
                                  'https://www.unfoldingword.org/utn and https://www.unfoldingword.org/utw) and use MACULA '
                                  'Greek Linguistic Datasets, available at https://github.com/Clear-Bible/macula-greek/ '
                                  '(CC BY 4.0), whose Greek words are the SBLGNT (https://github.com/LogosBible/SBLGNT, CC BY '
                                  '4.0, Society of Biblical Literature and Logos Bible Software) with Berean interlinear '
                                  'glosses (public domain). This file is shared under CC BY-SA 4.0.'),
        'provenance_key': PROVENANCE_KEY,
        'verses': out,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('passage', help='e.g. Mrk.1.1-15')
    ap.add_argument('--raw', help='folder with tagnt-*.txt (default $MTS_TAGNT_DIR or data/raw)')
    ap.add_argument('--base', default='NA28', choices=EDITIONS, help='edition used as the base text')
    ap.add_argument('--out', help='write JSON here instead of stdout')
    a = ap.parse_args(argv)
    data = build(a.passage, a.raw, a.base)
    text = json.dumps(data, ensure_ascii=False, indent=1)
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as f:
            f.write(text + '\n')
    else:
        sys.stdout.write(text + '\n')


if __name__ == '__main__':
    main()
