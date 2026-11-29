"""Build mts/context_notes.json (stage b context notes) from open sources instead of hand-written notes.

Sources, in the order notes are shown for a verse:
  1. unfoldingWord Translation Notes (en_tn, CC BY-SA 4.0): verse notes on meaning, background, figures of speech,
     names, unknown things and text variants. Notes only about target-language grammar form are dropped (TN_DROP).
  2. unfoldingWord Translation Words (en_tw, CC BY-SA 4.0), linked to the verse by unfoldingWord Translation Words
     Links (en_twl, CC BY-SA 4.0): the definition of each key term, name or other term in the verse.
  3. MACULA Greek (SBLGNT lowfat trees, CC BY 4.0, Clear Bible / Biblica): predicate and subject of clauses that
     have a predicate noun or adjective, periphrastic verb phrases, and who each pronoun refers to. The wording is
     OSS wording over MACULA data. The Louw-Nida `ln` and `domain` fields (UBS MARBLE, "used with permission") are
     not open and are not used or copied.
  4. mts/oss_notes.json: notes neither source covers, each labelled "OSS note, not sourced".

The output is a derivative of unfoldingWord material and is shared under CC BY-SA 4.0. Changes made: notes
filtered by support reference, Markdown links and bold removed, line breaks joined, Translation Words definitions
shortened to the first paragraph and the first three points, en and em dashes replaced (see clean()).

Standard library only. Raw data: --raw, then $MTS_RAW_DIR, then data/raw (scripts/fetch_data.sh downloads it).

    python3 -I mts/build_context_notes.py Luk.1.1-4 Jhn.1.1-18 Mrk.1.1-15
"""
import argparse, csv, json, os, re, sys, unicodedata
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import meaning  # noqa: E402  (parse_passage, read_words)

USFM = {'Mat': 'MAT', 'Mrk': 'MRK', 'Luk': 'LUK', 'Jhn': 'JHN'}
LOWFAT = {'Mat': '01-matthew.xml', 'Mrk': '02-mark.xml', 'Luk': '03-luke.xml', 'Jhn': '04-john.xml'}
XMLID = '{http://www.w3.org/XML/1998/namespace}id'

# Translation Notes whose support reference is only about the target language's grammar or layout. Everything
# else (meaning, background, metaphor, idiom, names, unknowns, variants, Son of God terms, contrast) is kept.
TN_DROP = {
    'figs-activepassive', 'writing-pronouns', 'figs-abstractnouns', 'figs-yousingular', 'figs-exclusive',
    'figs-go', 'figs-gendernotations', 'writing-newevent', 'figs-ellipsis', 'translate-tense',
    'figs-quotesinquotes', 'grammar-collectivenouns', 'figs-youformal', 'figs-explicitinfo', 'figs-quotations',
    'writing-participants', 'grammar-connect-time-sequential', 'figs-doublenegatives', 'figs-exclamations',
    'figs-infostructure', 'translate-numbers', 'translate-ordinal', 'figs-rquestion', 'figs-you',
    'writing-quotations',
}
# A note in a dropped category is still kept when it points to another chapter or book for context (for example
# Mark 1:2 naming Malachi and Isaiah, or Mark 1:14 pointing to Mark 6:17-29 for who arrested John).


def links_elsewhere(note, chapter):
    for m in re.finditer(r'\]\(\.\./(\.\./[^)]*|(\d+)/[^)]*)\)', note):
        if m.group(2) is None or int(m.group(2)) != chapter:
            return True
    return False

# The upstream commits this file was last built from (read from the Door43 and GitHub APIs on 2026-11-28). A
# rebuild from these commits gives the same notes; fetch them with, for example,
# https://git.door43.org/unfoldingWord/en_tn/raw/commit/<commit>/tn_JHN.tsv
UPSTREAM = {
    'en_tn': {'commit': 'efca024fa70f00dbaefefad9b82ef2e2255f77f2', 'date': '2026-11-26'},
    'en_twl': {'commit': 'e202dc0d39c770fd5fc3d15679025fc2431a5191', 'date': '2026-11-26'},
    'en_tw': {'commit': '10bdb978fda3a60236993e28e8de647180b8bb71', 'date': '2026-11-24'},
    'macula-greek': {'commit': '8423afe47b9e8f24b7772e808af45c7159a6fe7e', 'date': '2026-07-07'},
}

LIC_SA = 'CC BY-SA 4.0'
LIC_BY = 'CC BY 4.0'
TN_URL = 'https://git.door43.org/unfoldingWord/en_tn'
TW_URL = 'https://git.door43.org/unfoldingWord/en_tw'
MACULA_URL = 'https://github.com/Clear-Bible/macula-greek/'


def clean(s):
    s = s.replace('\\n', '\n')
    s = re.sub(r'\(See: \[\[rc://[^\]]*\]\]\)', '', s)
    s = re.sub(r'\[\[rc://[^\]]*\]\]', '', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = s.replace('**', '').replace('\u2013', '-').replace('\u2015', ', ').replace('\u2014', ', ')
    s = re.sub(r'#+\s*', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s.replace(' ,', ',').replace(',,', ',')


def strip_accents(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^\w]', '', s)


def base_forms(words):
    """Accent-free surface forms and lemmas of the base-text words, to align MACULA (SBLGNT) words."""
    out = set()
    for w in words:
        out.add(strip_accents(w['greek']))
        out.update(strip_accents(x) for x in w['lemma'].split(','))
    return out


def osis_to_usfm_ref(ref):
    b, c, v = ref.split('.')
    return USFM[b], '%d:%d' % (int(c), int(v))


def read_tsv(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


# ---------------------------------------------------------------- unfoldingWord

def tn_notes(raw, ref):
    code, cv = osis_to_usfm_ref(ref)
    out, dropped = [], []
    for r in read_tsv(os.path.join(raw, 'tn', 'tn_%s.tsv' % code)):
        if r['Reference'] != cv:
            continue
        sup = (r['SupportReference'] or '').rsplit('/', 1)[-1]
        if sup in TN_DROP and not links_elsewhere(r['Note'], int(cv.split(':')[0])):
            dropped.append(r['ID'])
            continue
        out.append({'about': '%s: %s' % (sup.replace('-', ' ') or 'note', r['Quote'].replace(' & ', ' ... ')),
                    'note': clean(r['Note']), 'greek': r['Quote'],
                    'source': 'unfoldingWord Translation Notes', 'source_id': 'tn %s %s %s' % (code, cv, r['ID']),
                    'source_url': '%s/src/branch/master/tn_%s.tsv' % (TN_URL, code), 'license': LIC_SA})
    return out, dropped


def tw_definition(raw, link):
    rel = link.split('/tw/dict/', 1)[1]
    path = os.path.join(raw, 'tw', 'en_tw', rel + '.md')
    with open(path, encoding='utf-8') as f:
        text = f.read()
    title = text.split('\n', 1)[0].lstrip('# ').strip()
    m = re.search(r'^## (?:Definition|Facts):?\s*\n(.*?)(?=^## |\Z)', text, re.S | re.M)
    body = m.group(1).strip() if m else ''
    paras = [p.strip() for p in re.split(r'\n\s*\n', body) if p.strip()]
    first = paras[0] if paras else ''
    bullets = [ln[2:] for p in paras[1:] for ln in p.split('\n') if ln.startswith('* ')][:3]
    if first.startswith('* '):
        bullets = [ln[2:] for ln in first.split('\n') if ln.startswith('* ')][:3]
        first = ''
    note = ' '.join([first] + bullets)
    return title, clean(note), rel


def tw_notes(raw, ref):
    code, cv = osis_to_usfm_ref(ref)
    out, seen = [], set()
    for r in read_tsv(os.path.join(raw, 'twl', 'twl_%s.tsv' % code)):
        if r['Reference'] != cv or r['TWLink'] in seen:
            continue
        seen.add(r['TWLink'])
        title, note, rel = tw_definition(raw, r['TWLink'])
        out.append({'about': '%s (%s)' % (title, r['OrigWords']), 'note': note, 'greek': r['OrigWords'],
                    'tags': r['Tags'], 'source': 'unfoldingWord Translation Words',
                    'source_id': 'tw %s; twl %s %s %s' % (rel, code, cv, r['ID']),
                    'source_url': '%s/src/branch/master/%s.md' % (TW_URL, rel), 'license': LIC_SA})
    return out


# ---------------------------------------------------------------- MACULA

class Macula:
    def __init__(self, raw, book):
        path = os.path.join(raw, 'macula', LOWFAT[book])
        self.root = ET.parse(path).getroot()
        self.parent = {c: p for p in self.root.iter() for c in p}
        self.by_id = {w.get(XMLID): w for w in self.root.iter('w')}

    @staticmethod
    def verse_of(w):
        b, rest = w.get('ref').split(' ')
        return rest.split('!')[0]

    @staticmethod
    def words(e):
        return [w for w in e.iter('w')]

    def text(self, e):
        return ' '.join(w.text for w in self.words(e))

    def gloss(self, e):
        return ' '.join(w.get('gloss') or '' for w in self.words(e)).replace('[', '').replace(']', '').strip()

    def notes(self, ref, base_lemmas, log):
        code, cv = osis_to_usfm_ref(ref)
        mine = [w for w in self.root.iter('w') if w.get('ref', '').startswith('%s %s!' % (code, cv))]
        out = []
        ids = {w.get(XMLID) for w in mine}
        base_lemmas = base_forms(base_lemmas)
        for w in mine:
            if strip_accents(w.text) not in base_lemmas and strip_accents(w.get('lemma', '')) not in base_lemmas:
                log.append('%s: MACULA (SBLGNT) word %s not in the base text; notes on it are left out'
                           % (ref, w.text))
                ids.discard(w.get(XMLID))
        # Clauses with a predicate (role p): subject, verb, predicate.
        done = set()
        for w in mine:
            node = w
            while node is not None and not (node.tag == 'wg' and node.get('class') == 'cl'
                                            and any(c.get('role') == 'p' for c in node)):
                node = self.parent.get(node)
            if node is None or id(node) in done:
                continue
            done.add(id(node))
            parts = {c.get('role'): c for c in node if c.get('role') in ('s', 'v', 'vc', 'p')}
            if 'p' not in parts or not all(x.get(XMLID) in ids for x in self.words(parts['p'])):
                continue
            if parts['p'].tag == 'wg' and parts['p'].get('class') not in ('np', 'adjp'):
                continue
            if parts['p'].tag == 'w' and parts['p'].get('class') not in ('noun', 'adj'):
                continue
            subj = parts.get('s')
            verb = parts.get('vc') or parts.get('v')
            note = 'MACULA marks "%s" (%s) as the predicate' % (self.text(parts['p']), self.gloss(parts['p']))
            if subj is not None:
                note += ' and "%s" (%s) as the subject' % (self.text(subj), self.gloss(subj))
            else:
                note += '; the subject is not written as a separate word'
            if verb is not None:
                note += ', joined by "%s"' % self.text(verb)
            note += '.'
            out.append(self.entry(ref, 'syntax: predicate (%s)' % self.text(parts['p']), note, 'role=p rule=%s' %
                                  (node.get('rule') or '')))
        # Periphrastic verb phrases: a form of eimi with a participle in one verb group.
        for wg in self.root.iter('wg'):
            if wg.get('rule') != 'BeVerb':
                continue
            ws = self.words(wg)
            if not ws or not all(x.get(XMLID) in ids for x in ws):
                continue
            if any(x.get('mood') == 'participle' for x in ws):
                cl = self.parent.get(wg)
                subj = next((c for c in cl if c.get('role') == 's'), None) if cl is not None else None
                note = 'MACULA reads "%s" (%s) as one verb phrase' % (self.text(wg), self.gloss(wg))
                if subj is not None:
                    note += ' whose subject is "%s" (%s)' % (self.text(subj), self.gloss(subj))
                note += '.'
                out.append(self.entry(ref, 'syntax: verb phrase (%s)' % self.text(wg), note, 'rule=BeVerb'))
        # Who the pronouns refer to.
        refs = []
        for w in mine:
            if w.get('class') != 'pron' or not w.get('referent') or w.get(XMLID) not in ids:
                continue
            targets = [self.by_id.get(t) for t in w.get('referent').split()]
            targets = [t for t in targets if t is not None]
            if not targets:
                continue
            where = ['%s%s' % (t.text, '' if self.verse_of(t) == cv else ' (%s)' % self.verse_of(t))
                     for t in targets]
            item = '%s (%s) = %s' % (w.text, w.get('gloss') or '', ' and '.join(where))
            if item not in refs:
                refs.append(item)
        if refs:
            out.append(self.entry(ref, 'who the pronouns refer to',
                                  'MACULA participant referents: ' + '; '.join(refs) + '.', 'referent'))
        return out

    @staticmethod
    def entry(ref, about, note, data):
        return {'about': about, 'note': note, 'source': 'MACULA Greek (SBLGNT), OSS wording over MACULA data',
                'source_id': 'macula %s %s' % (ref, data), 'source_url': MACULA_URL, 'license': LIC_BY}


# ---------------------------------------------------------------- OpenBible cross references (for OSS notes)

OPENBIBLE_BOOK = {'Mat': 'Matt', 'Mrk': 'Mark', 'Luk': 'Luke', 'Jhn': 'John'}


def read_xrefs(raw):
    path = os.path.join(raw, 'xref', 'cross_references.txt')
    out = {}
    with open(path, encoding='utf-8') as f:
        f.readline()
        for line in f:
            p = line.rstrip('\n').split('\t')
            if len(p) >= 3:
                out[(p[0], p[1].split('-')[0])] = int(p[2] or 0)
    return out


def xref_support(xrefs, ref, targets):
    b, c, v = ref.split('.')
    frm = '%s.%s.%s' % (OPENBIBLE_BOOK[b], c, v)
    out = []
    for t in targets:
        votes = xrefs.get((frm, t))
        out.append({'to': t, 'openbible_votes': votes} if votes is not None else {'to': t, 'openbible_votes': None,
                                                                                  'openbible': 'not linked'})
    return out


# ---------------------------------------------------------------- build

def build(passages, raw):
    oss = json.load(open(os.path.join(HERE, 'oss_notes.json'), encoding='utf-8'))
    by_ref, dropped, log = {}, {}, []
    xrefs = read_xrefs(raw)
    maculas = {}
    for passage in passages:
        book, start, end = meaning.parse_passage(passage)
        words = meaning.read_words(os.environ.get('MTS_TAGNT_DIR') or raw, book, start, end)
        refs = []
        for w in words:
            if w['ref'] not in refs:
                refs.append(w['ref'])
        if book not in maculas:
            maculas[book] = Macula(raw, book)
        for ref in refs:
            base_lemmas = [w for w in words if w['ref'] == ref]
            tn, drop = tn_notes(raw, ref)
            notes = tn + tw_notes(raw, ref) + maculas[book].notes(ref, base_lemmas, log)
            for n in oss['by_ref'].get(ref, []):
                entry = {'about': n['about'], 'note': n['note'], 'source': 'OSS note, not sourced',
                         'source_id': 'mts/oss_notes.json', 'license': LIC_SA}
                if n.get('xrefs'):
                    entry['xref_check'] = xref_support(xrefs, ref, n['xrefs'])
                notes.append(entry)
            by_ref[ref] = notes
            dropped[ref] = drop
    return {
        'about': ('MTS context notes (stage b), built by mts/build_context_notes.py from unfoldingWord Translation '
                  'Notes, unfoldingWord Translation Words (via Translation Words Links) and MACULA Greek, plus '
                  'OSS notes where none of these covers the point. Notes sit beside the text and never enter it. '
                  'Every note carries its source, source id and licence.'),
        'status': 'draft, not reviewed: sourced notes are as published by their sources, with the changes listed; OSS notes need a human',
        'license': LIC_SA,
        'attribution': [
            'The original work by unfoldingWord is available from https://www.unfoldingword.org/utn (Translation '
            'Notes) and https://www.unfoldingword.org/utw (Translation Words, Translation Words Links). CC BY-SA '
            '4.0. This file is a modified derivative and is not endorsed by unfoldingWord.',
            'OpenBible.info cross references (https://www.openbible.info/labs/cross-references/, CC BY 4.0) are '
            'used only to check the Bible references in OSS notes (xref_check).',
            'MACULA Greek Linguistic Datasets, available at https://github.com/Clear-Bible/macula-greek/ (CC BY '
            '4.0, Biblica, Inc). Its syntax trees and participant referents are used; the Louw-Nida domain fields '
            '(UBS MARBLE, used with permission) are not. The Greek words quoted are the SBLGNT (SBL Greek New '
            'Testament, https://github.com/LogosBible/SBLGNT, CC BY 4.0, Society of Biblical Literature and Logos '
            'Bible Software) as carried in the trees; the glosses are the Berean interlinear (public domain).',
        ],
        'changes': ('Translation Notes filtered (support references in tn_dropped_support_refs are dropped as '
                    'grammar-form advice unless the note points to another chapter or book); Markdown '
                    'links and bold removed; line breaks joined; Translation Words definitions shortened to the '
                    'first paragraph and first three points; en dashes replaced with hyphens and em dashes with '
                    'commas; MACULA data restated in OSS sentences.'),
        'passages': list(passages),
        'upstream': UPSTREAM,
        'tn_dropped_support_refs': sorted(TN_DROP),
        'tn_dropped_ids': dropped,
        'macula_not_aligned': log,
        'by_ref': by_ref,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('passages', nargs='+')
    ap.add_argument('--raw', default=os.environ.get('MTS_RAW_DIR') or os.path.join(ROOT, 'data', 'raw'))
    ap.add_argument('--out', default=os.path.join(HERE, 'context_notes.json'))
    a = ap.parse_args(argv)
    data = build(a.passages, a.raw)
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')
    n = sum(len(v) for v in data['by_ref'].values())
    print('%s: %d notes for %d verses; %d MACULA words not aligned' % (a.out, n, len(data['by_ref']),
                                                                      len(data['macula_not_aligned'])))


if __name__ == '__main__':
    main()
