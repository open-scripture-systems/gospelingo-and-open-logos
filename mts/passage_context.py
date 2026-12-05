"""MTS stage (b2): what a whole passage needs before anyone translates it, as JSON. Every item names its origin.

Stage (b) (meaning.py) works word by word and verse by verse. It cannot say where and when the scene happens, which
words the author repeats, which images run through the passage, how this author writes, or what a listener should be
able to answer afterwards. This script adds that, for one passage and the scene before it (the frame).

"Context" here means the context of the Bible passage. It does not mean the reader's own town: local information goes
into notes and study guides and never into the text (project decision, 2026-12-04). The output has an empty
`reader_local_context` list with that rule, so that nobody has to guess where such information would go.

Sources, each with its licence on the item:
  STEPBible TAGNT (CC BY 4.0)                the Greek words: names, time words, repetition, sentence links, style
  STEPBible TIPNR (CC BY 4.0)                coordinates of places only. Its English Brief, Short and Article texts are
                                             NOT used: the file says they are adapted from the output of a language
                                             model, so they are not an independent source.
  STEPBible TBESG / Abbott-Smith (CC BY 4.0) which words belong to one root (krino, krisis)
  unfoldingWord Translation Notes (CC BY-SA) book and chapter introductions, figures of speech
  unfoldingWord Translation Words (CC BY-SA) key terms and customs named in the frame
  unfoldingWord Translation Questions (CC BY-SA) what a listener should be able to answer
  OpenBible.info cross references (CC BY)    the most voted links of each verse
  WEB, BSB, ULT, Freedom Bible, Kougo-yaku   only where their quotation marks close, to show who is taken to speak

The unfoldingWord files are read at pinned commits (PINNED), so that a rebuild gives the same output. Standard library
only.

    python3 -I mts/passage_context.py Jhn.3.16-21 --frame Jhn.2.23-3.15 --out mts/pilot/context/Jhn.3.16-21.json
"""
import argparse, csv, json, math, os, re, sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_context_notes as bcn  # noqa: E402
import meaning  # noqa: E402

BY, SA = 'CC BY 4.0', 'CC BY-SA 4.0'
DOOR43 = 'https://git.door43.org/unfoldingWord'
PINNED = {
    'en_tn': {'commit': bcn.UPSTREAM['en_tn']['commit'], 'file': 'tn_%s.tsv'},
    'en_twl': {'commit': bcn.UPSTREAM['en_twl']['commit'], 'file': 'twl_%s.tsv'},
    'en_tw': {'commit': bcn.UPSTREAM['en_tw']['commit'], 'file': 'bible/**'},
    'en_tq': {'commit': '768b3530a79cfe5594a4af73f1e14e5e5d25ba10', 'file': 'tq_%s.tsv'},
    'TIPNR': {'commit': 'be4191f0082aeedddb0eff0c02c966292b2bd641', 'file': 'tipnr.txt'},
}
# Words that tell the time or a feast. A short list written for MTS; a person may add to it.
TIME_WORDS = {'G3571': 'night', 'G2250': 'day', 'G5610': 'hour', 'G1859': 'feast', 'G3957': 'Passover',
              'G4521': 'Sabbath', 'G4404': 'early morning', 'G3798': 'evening', 'G2094': 'year', 'G3376': 'month',
              'G1887': 'next day'}
# Figures of speech in Translation Notes, and what rule P4, P5 or P13 of the preface asks of a draft.
FIGURES = {
    'figs-metaphor': 'metaphor: keep the image in the text, explain it only in a note (P5)',
    'figs-metonymy': 'one thing named for another: keep the word, explain it only in a note (P5)',
    'figs-synecdoche': 'a part for the whole: keep the word, explain it only in a note (P5)',
    'figs-parallelism': 'the thought is said twice: say it twice (P4)',
    'figs-doublet': 'two words for one thought: keep both (P4)',
    'figs-idiom': 'idiom: say what it means, give the literal words in a note (P2)',
    'figs-hyperbole': 'strong wording on purpose: do not weaken it (P13)',
    'figs-litotes': 'an understatement on purpose: keep the force (P13)',
    'figs-irony': 'irony: the reader must be able to hear it (P13)',
    'figs-rquestion': 'a question that is not asking for information: keep the challenge (P13)',
    'figs-personification': 'a thing spoken of as a person: keep the image (P5)',
    'figs-simile': 'comparison: keep both sides (P5)',
    'figs-merism': 'two ends for the whole: keep both (P5)',
    'figs-123person': 'the speaker speaks of himself as another person: keep the person (P12)',
}
# Parts of speech that carry content (TAGNT morphology heads).
CONTENT = ('N', 'V', 'A', 'ADV')
# Words too general to be called a repetition an author chose.
NOT_REPETITION = {'G1510', 'G2192', 'G3004', 'G1096', 'G4160', 'G3756', 'G3361', 'G3956'}


def origin(source, licence, source_id='', url='', kind='sourced'):
    o = {'origin': kind, 'source': source, 'license': licence}
    if source_id:
        o['source_id'] = source_id
    if url:
        o['source_url'] = url
    return o


AUTO = dict(origin('STEPBible TAGNT, counted by mts/passage_context.py', BY, kind='auto'))


def head(w):
    return w['morph'].split('-')[0]


def base_words(words, base):
    out = []
    for w in words:
        r = meaning.reading_in(w, base)
        if r is not None:
            out.append(r)
    return out


def rows(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


# ---------------------------------------------------------------- setting (book and chapter introductions)

def intro_sections(markdown):
    """[(heading, text)] of one Translation Notes introduction. Headings lose their marks, text is cleaned."""
    text = markdown.replace('\\n', '\n')
    parts = re.split(r'^(#{2,})\s*(.+)$', text, flags=re.M)
    out = []
    for i in range(1, len(parts) - 2, 3):
        title, body = bcn.clean(parts[i + 1]).strip(), bcn.clean(parts[i + 2])
        if body:
            out.append((title, body))
    return out


# Introduction headings that are advice on page layout or titles, not on understanding the passage.
SKIP_INTRO = re.compile(r'how should the title|structure and formatting|what are the major issues in the text|'
                        r'outline of', re.I)


def setting(raw, book, chapters):
    code = bcn.USFM[book]
    out = []
    for r in rows(os.path.join(raw, 'tn_%s.tsv' % code)):
        ch, _, vs = r['Reference'].partition(':')
        if vs != 'intro' or not (ch == 'front' or (ch.isdigit() and int(ch) in chapters)):
            continue
        for title, body in intro_sections(r['Note']):
            if SKIP_INTRO.search(title):
                continue
            out.append(dict({'scope': 'book' if ch == 'front' else 'chapter %s' % ch, 'topic': title, 'note': body},
                            **origin('unfoldingWord Translation Notes', SA, 'tn %s %s %s' % (code, r['Reference'], r['ID']),
                                     '%s/en_tn/src/commit/%s/tn_%s.tsv' % (DOOR43, PINNED['en_tn']['commit'], code))))
    return out


# ---------------------------------------------------------------- scene (people, places, time)

def tipnr_index(path):
    """{dStrong: {'name', 'coordinates'}} from TIPNR. Its description texts are not read (see the top of this file)."""
    out, rec = {}, None
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.startswith('$='):
                rec = {'new': True}
                continue
            if rec is None:
                continue
            p = line.rstrip('\n').split('\t')
            if rec.get('new'):
                if '@' not in p[0]:
                    rec = None
                    continue
                rec = {'name': p[0].split('@')[0].replace('_', ' ')}
                m = re.search(r'maps/@(-?[\d.]+),(-?[\d.]+)', line)
                if m:
                    rec['coordinates'] = [float(m.group(1)), float(m.group(2))]
            elif p[0].startswith('\u2013'):
                for s in re.findall(r'(G\d+[A-Z]?)«', p[2] if len(p) > 2 else ''):
                    out.setdefault(s, rec)
    return out


def scene(words, tipnr, raw, book, start, end):
    people, times = OrderedDict(), OrderedDict()
    for w in words:
        tag = w['morph'].rsplit('-', 1)[-1] if '-' in w['morph'] else ''
        if w['strong'] in TIME_WORDS:
            e = times.setdefault(w['strong'], dict({'word': w['lemma'], 'strong': w['strong'],
                                                    'meaning': TIME_WORDS[w['strong']], 'refs': []}, **AUTO))
            if w['ref'] not in e['refs']:
                e['refs'].append(w['ref'])
        elif head(w) == 'N' and tag in ('P', 'L', 'LG', 'PG', 'G', 'T') and w['strong'] not in ('G2316', 'G5207', 'G0444'):
            raw_s = w['strongs_raw'].split()[0] if w['strongs_raw'] else w['strong']
            rec = tipnr.get(raw_s) or tipnr.get(w['strong'])
            e = people.setdefault(w['strong'], dict({'greek': w['lemma'], 'strong': w['strong'],
                                                     'english': w['lemma_gloss'], 'refs_here': []}, **AUTO))
            if w['ref'] not in e['refs_here']:
                e['refs_here'].append(w['ref'])
            if tag == 'L' and rec and rec.get('coordinates') and 'coordinates' not in e:
                e['coordinates'] = rec['coordinates']
                e['coordinates_origin'] = origin('STEPBible TIPNR', BY, raw_s, 'https://STEPBible.github.io/STEPBible-Data')
    return {'people_places_groups': list(people.values()), 'time_words': list(times.values()),
            'terms': twl_terms(raw, book, start, end), 'questions': questions(raw, book, start, end)}


def twl_terms(raw, book, start, end):
    """Translation Words linked to the verses: each article once, with the verses that use it."""
    code = bcn.USFM[book]
    out = OrderedDict()
    for r in rows(os.path.join(raw, 'twl_%s.tsv' % code)):
        c, _, v = r['Reference'].partition(':')
        if not (c.isdigit() and v.isdigit()) or not meaning.in_range(int(c), int(v), start, end):
            continue
        ref = '%s.%s.%s' % (book, c, v)
        if r['TWLink'] not in out:
            title, note, rel = bcn.tw_definition(raw, r['TWLink'])
            out[r['TWLink']] = dict({'term': title, 'article': rel, 'greek': [], 'refs': [], 'definition': note},
                                    **origin('unfoldingWord Translation Words', SA, 'tw %s' % rel,
                                             '%s/en_tw/src/commit/%s/%s.md' % (DOOR43, PINNED['en_tw']['commit'], rel)))
        e = out[r['TWLink']]
        if r['OrigWords'] not in e['greek']:
            e['greek'].append(r['OrigWords'])
        if ref not in e['refs']:
            e['refs'].append(ref)
    return list(out.values())


# ---------------------------------------------------------------- repetition, links, style

def roots(path):
    """{strong: root lemma} where Abbott-Smith (in TBESG) opens an entry with its root in round brackets."""
    out = {}
    if not os.path.exists(path):
        return out
    with open(path, encoding='utf-8') as f:
        for line in f:
            p = line.split('\t')
            if len(p) < 8 or not re.match(r'G\d{4}', p[0]):
                continue
            m = re.search(r'\(\s*(?:<[^>]+>)*\s*(?:from\s+)?([Ͱ-Ͽἀ-῿]{3,})\s*(?:<[^>]+>)*\s*[),]', p[7][:160])
            if m:
                out.setdefault(p[0][:5], meaning.nfc(m.group(1)))
    return out


def repetition(words, root_of, book_counts):
    by = OrderedDict()
    for w in words:
        if head(w) not in CONTENT or not w['strong'] or w['strong'] in NOT_REPETITION:
            continue
        e = by.setdefault(w['strong'], {'lemma': w['lemma'], 'strong': w['strong'], 'sense': w['lemma_gloss'],
                                        'count': 0, 'refs': {}, 'count_in_book': book_counts[w['strong']]})
        e['count'] += 1
        e['refs'].setdefault(w['ref'], []).append(w['greek'].strip('.,·;¶'))
    repeated = [dict(e, **AUTO) for e in by.values() if e['count'] > 1]
    repeated.sort(key=lambda e: (-e['count'], e['strong']))
    fam = OrderedDict()
    lemma_to_strong = {e['lemma'].split(',')[0].strip(): s for s, e in by.items()}
    for s, e in by.items():
        r = root_of.get(s)
        key = r if r else e['lemma'].split(',')[0].strip()
        fam.setdefault(key, []).append(s)
    families = [dict({'root': k, 'strongs': v, 'lemmas': [by[s]['lemma'] for s in v],
                      'count': sum(by[s]['count'] for s in v)},
                     **origin('root given in the Abbott-Smith entry in STEPBible TBESG; grouped by mts/passage_context.py',
                              BY, kind='auto'))
                for k, v in fam.items() if len(v) > 1 and k in lemma_to_strong]
    return {'lemmas': repeated, 'families': families}


def connections(words):
    """The linking words of the passage in order: they carry the argument and P2 says they are kept."""
    out = []
    for w in words:
        if head(w) == 'CONJ':
            out.append(dict({'ref': w['ref'], 'greek': w['greek'].strip('.,·;¶'), 'strong': w['strong'],
                             'sense': w['tagnt_gloss'] or w['lemma_gloss']}, **AUTO))
    return out


def log_likelihood(a, b, c, d):
    """Dunning's log-likelihood for a word seen a times in c words here and b times in d words elsewhere."""
    e1, e2 = c * (a + b) / (c + d), d * (a + b) / (c + d)
    return 2 * ((a * math.log(a / e1) if a else 0) + (b * math.log(b / e2) if b else 0))


def nt_counts(raw_dir, base):
    """{book: Counter(strong)} over the content words of the whole New Testament in one edition."""
    out = {}
    for path in meaning.tagnt_files(raw_dir):
        with open(path, encoding='utf-8-sig') as f:
            for line in f:
                m = meaning.REF_RE.match(line)
                if not m:
                    continue
                p = line.split('\t')
                if base not in [re.split('[»«]', e)[0] for e in p[5].strip().split('+')]:
                    continue
                s, _, morph = p[3].partition('=')
                if morph.split('-')[0] in CONTENT:
                    out.setdefault(m.group(1), Counter())[meaning.strong_key(s)] += 1
    return out


def style(words, counts, book, limit=12):
    here = counts[book]
    rest = Counter()
    for b, c in counts.items():
        if b != book:
            rest.update(c)
    n, m = sum(here.values()), sum(rest.values())
    out, seen = [], set()
    for w in words:
        s = w['strong']
        if s in seen or head(w) not in CONTENT or not here[s]:
            continue
        seen.add(s)
        a, b = here[s], rest[s]
        if a / n > b / m:
            g = log_likelihood(a, b, n, m)
            if g >= 10.83:  # chi-square, one degree of freedom, p < 0.001
                out.append({'lemma': w['lemma'], 'strong': s, 'sense': w['lemma_gloss'],
                            'per_1000_in_book': round(1000 * a / n, 2), 'per_1000_in_rest_of_nt': round(1000 * b / m, 2),
                            'log_likelihood': round(g, 1)})
    out.sort(key=lambda e: -e['log_likelihood'])
    return dict({'what': 'Words of this passage that this author uses clearly more than the rest of the New Testament '
                         '(content words, Dunning log-likelihood at or above 10.83). They are part of how the author '
                         'sounds, so a draft should not vary them for style.',
                 'words': out[:limit]}, **AUTO)


# ---------------------------------------------------------------- figures, questions, cross references, speech

def figures(raw, book, start, end):
    code = bcn.USFM[book]
    out = []
    for r in rows(os.path.join(raw, 'tn_%s.tsv' % code)):
        c, _, v = r['Reference'].partition(':')
        sup = (r['SupportReference'] or '').rsplit('/', 1)[-1]
        if sup not in FIGURES or not (c.isdigit() and v.isdigit()) or not meaning.in_range(int(c), int(v), start, end):
            continue
        out.append(dict({'ref': '%s.%s.%s' % (book, c, v), 'figure': sup.replace('figs-', ''),
                         'greek': r['Quote'].replace(' & ', ' ... '), 'note': bcn.clean(r['Note']),
                         'asks_of_the_draft': FIGURES[sup]},
                        **origin('unfoldingWord Translation Notes; the last line is the MTS preface', SA,
                                 'tn %s %s %s' % (code, r['Reference'], r['ID']))))
    return out


def questions(raw, book, start, end):
    code = bcn.USFM[book]
    out = []
    for r in rows(os.path.join(raw, 'tq_%s.tsv' % code)):
        c, _, v = r['Reference'].partition(':')
        first = v.split('-')[0]
        if c.isdigit() and first.isdigit() and meaning.in_range(int(c), int(first), start, end):
            out.append(dict({'ref': '%s.%s.%s' % (book, c, v), 'question': bcn.clean(r['Question']).replace('Why wo not', 'Why will not'),  # a slip in the source
                             'answer': bcn.clean(r['Response'])},
                            **origin('unfoldingWord Translation Questions', SA, 'tq %s %s %s' % (code, r['Reference'], r['ID']),
                                     '%s/en_tq/src/commit/%s/tq_%s.tsv' % (DOOR43, PINNED['en_tq']['commit'], code))))
    return out


def cross_references(path, refs, top=4):
    want = {}
    for r in refs:
        b, c, v = r.split('.')
        want['%s.%s.%s' % (bcn.OPENBIBLE_BOOK[b], c, v)] = r
    found = {r: [] for r in refs}
    with open(path, encoding='utf-8') as f:
        f.readline()
        for line in f:
            p = line.rstrip('\n').split('\t')
            if p[0] in want:
                found[want[p[0]]].append((int(p[2] or 0), p[1]))
    out = []
    for r in refs:
        best = sorted(found[r], key=lambda x: (-x[0], x[1]))[:top]
        out.append(dict({'ref': r, 'links': [{'to': t, 'votes': n} for n, t in best]},
                        **origin('OpenBible.info cross references', BY, url='https://www.openbible.info/labs/cross-references/')))
    return out


def speech(texts_dir, book, start, end):
    """Who is taken to speak: in each text, is the passage inside quotation marks? Only the marks are read, no wording."""
    out = []
    for tid in ('web', 'bsb', 'ult', 'jpnm', 'kougo'):
        path = os.path.join(texts_dir, tid + '.jsonl')
        if not os.path.exists(path):
            continue
        state, opened, closes = False, None, None
        with open(path, encoding='utf-8') as f:
            for line in f:
                r = json.loads(line)
                b, c, v = r['ref'].split('.')
                if b != book or int(c) != start[0] or (int(c), int(v)) > end:
                    continue
                inside = (int(c), int(v)) >= start
                if (int(c), int(v)) == start:
                    opened = state
                for ch in r['text']:
                    if ch in '“「':
                        state = True
                    elif ch in '”」':
                        state = False
                        if inside:
                            closes = r['ref']
        out.append(dict({'text': tid, 'passage_starts_inside_a_quotation': opened, 'quotation_closes_at': closes},
                        **origin('quotation marks of the %s text' % tid.upper(), 'see bench/text/targets/%s.json' % tid, kind='auto')))
    return {'editions': out, 'note': 'Greek has no quotation marks. Where editors differ the draft follows rule P12.'}


# ---------------------------------------------------------------- build

def build(passage, frame, raw=None, base='NA28', pinned=None, texts_dir=None):
    raw = raw or os.environ.get('MTS_RAW_DIR') or os.path.join(ROOT, 'data', 'raw')
    pinned = pinned or os.path.join(raw, 'mts-pinned')
    texts_dir = texts_dir or os.path.join(ROOT, 'data', 'bench-texts')
    book, start, end = meaning.parse_passage(passage)
    if book not in bcn.USFM:
        raise ValueError('only the Gospels are set up so far: %s' % book)
    fbook, fstart, fend = meaning.parse_passage(frame)
    if fbook != book or fend >= start:
        raise ValueError('the frame must be the verses before the passage in the same book')
    words = base_words(meaning.read_words(raw, book, start, end), base)
    fwords = base_words(meaning.read_words(raw, book, fstart, fend), base)
    if not words or not fwords:
        raise LookupError('no TAGNT words for %s or %s' % (passage, frame))
    refs = list(OrderedDict.fromkeys(w['ref'] for w in words))
    counts = nt_counts(raw, base)
    tipnr = tipnr_index(os.path.join(pinned, 'tipnr.txt'))
    root_of = roots(os.path.join(raw, 'lexicon', 'tbesg.txt'))
    return {
        'mts_version': 'pilot-0.2', 'stage': 'b2: passage context',
        'label': 'DRAFT, NOT SCRIPTURE. A study layer for translators and reviewers. No person has reviewed it.',
        'passage': passage, 'frame': frame, 'base': base,
        'meaning_of_context': ('The context of the Bible passage: scene, setting, terms, repetition, images, the author\'s way of '
                               'writing. Not the reader\'s own town.'),
        'license': SA + ' (it contains modified unfoldingWord material; the items that are not are marked CC BY 4.0)',
        'attribution': ('unfoldingWord Translation Notes, Words, Words Links and Questions (CC BY-SA 4.0, modified: filtered and '
                        'shortened; not endorsed by unfoldingWord); STEPBible TAGNT, TBESG and TIPNR (CC BY 4.0, Tyndale House '
                        'Cambridge, https://STEPBible.github.io/STEPBible-Data); OpenBible.info cross references (CC BY)'),
        'pinned': PINNED,
        'setting': setting(pinned, book, sorted(set(range(start[0], end[0] + 1)))),
        'scene': scene(fwords, tipnr, pinned, book, fstart, fend),
        'key_terms': twl_terms(pinned, book, start, end),
        'repetition': repetition(words, root_of, counts[book]),
        'connections': connections(words),
        'figures': figures(pinned, book, start, end),
        'style': style(words, counts, book),
        'cross_references': cross_references(os.path.join(pinned, 'cross_references.txt'), refs),
        'speech': speech(texts_dir, book, start, end),
        'comprehension_questions': questions(pinned, book, start, end),
        'reader_local_context': {'items': [], 'rule': 'Information about the reader\'s own place goes into notes and study guides, '
                                                      'never into the text (project decision, 2026-12-04; preface P6).'},
        'not_covered': ['archaeology and history outside the Bible (no open source with a per-verse link was found)',
                        'the oral sound of the Greek (rhythm, word play)',
                        'how the passage was read in church history'],
    }


def slim_open(ctx):
    """The part for the roles that write text: only what was counted from CC BY or public domain data. No unfoldingWord wording
    (CC BY-SA 4.0) goes in, so that the licence of a draft stays a free choice."""
    s = slim(ctx)
    return {k: s[k] for k in ('passage', 'scene_before_it', 'people_places_groups', 'time_words', 'repeated_words', 'word_families',
                              'linking_words', 'words_typical_of_this_author', 'who_speaks')}


def slim(ctx):
    """What a checking role needs, without ids and licences. The full file stays the record."""
    def keep(items, *keys):
        return [{k: i[k] for k in keys if k in i} for i in items]
    sc = ctx['scene']
    return {
        'passage': ctx['passage'], 'scene_before_it': ctx['frame'],
        'setting': keep(ctx['setting'], 'scope', 'topic', 'note'),
        'people_places_groups': keep(sc['people_places_groups'], 'greek', 'english', 'refs_here'),
        'customs_and_names_in_the_scene': ['%s: %s' % (t['term'], t['definition'][:260]) for t in sc['terms']
                                           if t['article'].split('/')[1] in ('names', 'other')
                                           or t['article'].endswith(('pharisee', 'rabbi', 'bornagain', 'sonofman', 'passover'))],
        'what_happened_just_before': ['%s %s %s' % (q['ref'], q['question'], q['answer']) for q in sc['questions']],
        'time_words': keep(sc['time_words'], 'word', 'meaning', 'refs'),
        'repeated_words': [{'lemma': e['lemma'], 'strong': e['strong'], 'sense': e['sense'], 'count': e['count'],
                            'refs': {r: len(f) for r, f in e['refs'].items()}} for e in ctx['repetition']['lemmas']],
        'word_families': keep(ctx['repetition']['families'], 'root', 'lemmas', 'count'),
        'linking_words': ['%s %s (%s)' % (c['ref'], c['greek'], c['sense']) for c in ctx['connections']],
        'figures': keep(ctx['figures'], 'ref', 'figure', 'greek', 'asks_of_the_draft'),
        'words_typical_of_this_author': ['%s (%s)' % (w['lemma'], w['sense']) for w in ctx['style']['words']],
        'who_speaks': {e['text']: {'inside_quotation': e['passage_starts_inside_a_quotation'],
                                   'closes_at': e['quotation_closes_at']} for e in ctx['speech']['editions']},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('passage')
    ap.add_argument('--frame', required=True, help='the verses before it that set the scene, e.g. Jhn.2.23-3.15')
    ap.add_argument('--raw')
    ap.add_argument('--base', default='NA28', choices=meaning.EDITIONS)
    ap.add_argument('--out')
    a = ap.parse_args(argv)
    data = build(a.passage, a.frame, a.raw, a.base)
    text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, 'w', encoding='utf-8') as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
