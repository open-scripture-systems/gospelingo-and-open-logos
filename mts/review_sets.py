"""Review sets for people who read Japanese: the Japanese screen text of the learning app, and the home-dialect drafts.

Both go on the verifier page (/learn/check/?set=ui, ?set=nagoya, ?set=mikawa, ?set=osaka, ?set=mikawaeast, ?set=nagoyamarkbook, ?set=nagoyamarkhome), one line per item, so that a reader can mark
each one Natural, Understandable but stiff or Wrong and write what they would say. Nothing here makes new wording.

  ui       Every two-language string of frontends/learn/index.html, check.html and common.js (the pairs written as
           name: ['English', 'Japanese']), with the English as the source. A machine wrote all of the Japanese and no person
           has checked it (frontends/learn/KNOWN-GAPS.md). Each string is run through the MTS checks that apply to plain text:
           the register of the reader profile (profiles/ja-seeker.json, です・ます) and the key terms (keyterms/ja.json, the
           "ja" edition). A finding is shown beside the line as a note from the computer, never applied by itself.
  nagoya,  The verses and the questions for people of an MTS run's hand-over (pilot/runs/<run>/HANDOVER.json), read as they
  mikawa,  are. A withheld run is refused, as on the dialect pages (scripts/dialect_pages.py), and sets() leaves it out.
  osaka,
  mikawaeast,
  nagoyamarkbook,
  nagoyamarkhome

  python3 -I mts/review_sets.py ui        # the strings with a finding, and the counts
  python3 -I mts/review_sets.py nagoya    # the items of one dialect set

Standard library only.
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEARN = os.path.join(ROOT, 'frontends', 'learn')
UI_FILES = ('index.html', 'check.html', 'common.js')
# Set names are lower-case letters only: the verifier page reads ?set=([a-z]+). The runs of 2026-12-10 in the register "modern mixed"
# (pilot/runs/*.modern) stand here where their own gate is open; Nagoya and West Mikawa keep the earlier runs while theirs are withheld.
RUNS = {'nagoya': ('Jhn.3.14-21.ja-nagoya.modern', {'en': 'Nagoya dialect', 'ja': '名古屋弁'}),
        'mikawa': ('Jhn.3.14-21.ja-mikawa-west.modern', {'en': 'West Mikawa dialect', 'ja': '西三河弁'}),
        'osaka': ('Jhn.3.14-21.ja-osaka.modern', {'en': 'Osaka dialect', 'ja': '大阪弁'}),
        'mikawaeast': ('Jhn.3.14-21.ja-mikawa-east', {'en': 'East Mikawa dialect', 'ja': '東三河弁'}),
        'nagoyamarkbook': ('Mrk.1.9-15.ja-nagoya-story-book', {'en': 'Nagoya dialect, Mark read as a book', 'ja': '名古屋弁（マルコ、本の語り）'}),
        'nagoyamarkhome': ('Mrk.1.9-15.ja-nagoya-story-home', {'en': 'Nagoya dialect, Mark told at home', 'ja': '名古屋弁（マルコ、家での語り）'})}
BOOKS = {'Jhn': ('John', 'ヨハネ'), 'Mrk': ('Mark', 'マルコ')}
PAGES = ('nagoya', 'mikawa')  # the sets that also have a page under languages/
DASHES = (chr(0x2014), chr(0x2013))
PARTS = {'onboarding': {'en': 'first setup', 'ja': 'はじめの設定'}, 'home': {'en': 'home', 'ja': 'ホーム'},
         'lesson': {'en': 'lessons', 'ja': 'レッスン'}, 'translating': {'en': 'translating', 'ja': '翻訳'},
         'index.html': {'en': 'the app', 'ja': 'アプリ'}, 'check.html': {'en': 'the review page', 'ja': '確認のページ'},
         'common.js': {'en': 'shared buttons', 'ja': '共通のボタン'}}

# name: ['English', 'Japanese'] with plain quoted strings; a pair built from variables is not a fixed string and is skipped.
STR = r"'((?:[^'\\]|\\.)*)'"
PAIR = re.compile(r"(\w+):\s*\[\s*" + STR + r"\s*,\s*" + STR + r"\s*\]")
SECTION = re.compile(r"/\*\s*([^*]{2,60}?)\s*\*/")
GROUP = re.compile(r"(\w+):\s*\{")


def unq(s):
    return re.sub(r"\\(.)", r"\1", s)


def ui_strings(folder=LEARN):
    """Every fixed English/Japanese pair, in file order, with the comment above it as its section. An id is the file and the
    key (and the group for a nested table such as v: { natural: [...] }); a key used twice in one file keeps a number."""
    out, seen = [], {}
    for name in UI_FILES:
        with open(os.path.join(folder, name), encoding='utf8') as f:
            src = f.read()
        marks = sorted([(m.start(), 's', m.group(1).strip()) for m in SECTION.finditer(src)] +
                       [(m.start(), 'p', m) for m in PAIR.finditer(src)] +
                       [(m.start(), 'g', (m.group(1), m.end())) for m in GROUP.finditer(src)], key=lambda t: t[0])
        section, group, depth_at = '', '', -1
        for pos, kind, val in marks:
            if kind == 's':
                section = val if len(val) <= 30 else section  # a short comment names a part of a table; a long one explains code
            elif kind == 'g':
                group, depth_at = val  # the name, and where its { ends
            else:
                key, en, ja = val.group(1), unq(val.group(2)), unq(val.group(3))
                if not en.strip() and not ja.strip():
                    continue
                if group and src.count('}', depth_at, pos) > src.count('{', depth_at, pos):  # the group closed before this pair
                    group = ''
                base = '%s:%s%s' % (name.split('.')[0], group + '.' if group else '', key)
                seen[base] = seen.get(base, 0) + 1
                sid = base if seen[base] == 1 else '%s.%d' % (base, seen[base])
                part = PARTS.get(section if name == 'index.html' else name, PARTS['index.html'])
                out.append({'id': sid, 'file': name, 'section': part, 'key': key, 'en': en, 'ja': ja})
    return out


def _load(path):
    with open(path, encoding='utf8') as f:
        return json.load(f)


def profile_register(pid='ja-seeker'):
    return _load(os.path.join(HERE, 'profiles', pid + '.json'))['register']


POLITE = re.compile(r'(です|ます|ません|ました|でした|ましょう|ください|でしょう|ませんか|ですか|なさい|どうぞ)')
SENTENCE_END = re.compile(r'[。？！?]')


def ui_checks(item, terms=None):
    """The findings of the MTS checks that apply to a line of screen text. Empty when nothing is found."""
    en, ja, found = item['en'], item['ja'], []
    if not ja.strip():
        found.append({'en': 'No Japanese.', 'ja': '日本語がありません。'})
    elif ja.strip() == en.strip() and re.search('[A-Za-z]{3}', en):
        found.append({'en': 'The Japanese is the same as the English.', 'ja': '日本語が英語のままです。'})
    if any(d in ja for d in DASHES):
        found.append({'en': 'Has a long dash.', 'ja': '長いダッシュがあります。'})
    # register (profile ja-seeker: です・ます): every full sentence should end politely; labels and button names are not sentences
    for s in [x for x in re.split(r'(?<=[。？！?])', ja) if SENTENCE_END.search(x)]:
        body = re.sub(r'[」』）)\s。？！?]+$', '', s)
        if len(body) > 6 and not POLITE.search(body[-8:]):
            found.append({'en': 'Ends without です・ます, the form of the reader profile (fine for a short heading; a reader decides): ' + s.strip(),
                          'ja': 'です・ますで終わっていない文です（短い見出しならよいかもしれません）：' + s.strip()})
            break
    for t in terms if terms is not None else key_terms():
        if re.search(r'\b%s\b' % re.escape(t['english']), en) and not re.search(t['match'], ja):
            found.append({'en': 'Key term: "%s" is %s in the key-term list (keyterms/ja.json).' % (t['english'], t['rendering']),
                          'ja': '大事なことば：「%s」は、ことばの一覧では「%s」です。' % (t['english'], t['rendering'])})
    return found


def key_terms():
    """The "ja" renderings of the key-term list, for the English words a screen line could use (God, Son, believe ...)."""
    out = []
    for t in _load(os.path.join(HERE, 'keyterms', 'ja.json'))['terms']:
        ed = (t.get('editions') or {}).get('ja')
        word = re.sub(r'^to ', '', t.get('english', '')).split(',')[0].strip()
        if ed and ed.get('match') and word[:1].isupper() and ' ' not in word:  # names such as God, Son, Spirit; not save or time
            out.append({'english': word, 'rendering': ed['rendering'], 'match': ed['match']})
    return out


def ui_items(folder=LEARN):
    """The verifier page's items of the set "ui"."""
    terms = key_terms()
    items = []
    for s in ui_strings(folder):
        items.append({'id': 'ui:' + s['id'], 'set': 'ui', 'kind': 'ui', 'state': 'draft',
                      'where': {'en': 'Screen text, ' + s['section']['en'], 'ja': '画面のことば：' + s['section']['ja']},
                      'text': s['ja'], 'reading': '', 'pronunciation': '', 'meaning': s['en'], 'check': ui_checks(s, terms)})
    return items


def q_ref(r, en, ja, passage):
    """Where a question points: one or more verses (Mrk.1.10, Mrk.1.12 -> Mark 1:10, 1:12), or the whole passage."""
    parts = [x.strip().split('.', 1)[1].replace('.', ':') for x in r.split(',') if x.strip().count('.') >= 2]
    if not parts:
        return {'en': '%s %s' % (en, passage), 'ja': '%s %s' % (ja, passage)}
    return {'en': en + ' ' + ', '.join(parts), 'ja': ja + ' ' + ', '.join(parts)}


def q_sha(text):
    """The fingerprint of a question's text that its options are written against (QUESTION-OPTIONS.json)."""
    return hashlib.sha1(text.encode('utf8')).hexdigest()[:8]


def question_options(run_dir):
    """The answers a reader can pick for each question of a run (pilot/runs/<run>/QUESTION-OPTIONS.json), by question id.
    Written by a person from what each question itself names; the page adds "not sure" and "something else"."""
    p = os.path.join(run_dir, 'QUESTION-OPTIONS.json')
    return _load(p)['questions'] if os.path.exists(p) else {}


def dialect_items(name, runs=os.path.join(HERE, 'pilot', 'runs')):
    """The verifier page's items of one dialect set: each verse of the hand-over beside the Freedom Bible, then its questions."""
    run, lang = RUNS[name]
    d = _load(os.path.join(runs, run, 'HANDOVER.json'))
    assert d['withheld'] is False and not d['withheld_because'], (run, 'is withheld: it must not be shown')
    assert all(v['origin'] == 'model-draft' for v in d['verses']), run
    ref = lambda r: r.split('.', 1)[1].replace('.', ':')
    passage = ref(run.split('.ja-')[0])  # Jhn.3.14-21 -> 3:14-21
    en, ja = BOOKS[run.split('.')[0]]
    items = []
    for v in d['verses']:
        items.append({'id': 'dialect:%s:%s#%s' % (name, v['ref'], v['draft_sha'][:8]), 'set': name, 'kind': 'dialect', 'state': 'draft',
                      'where': {'en': '%s, %s %s' % (lang['en'], en, passage), 'ja': '%s：%s %s' % (lang['ja'], ja, passage)},
                      'ref': {'en': en + ' ' + ref(v['ref']), 'ja': ja + ' ' + ref(v['ref'])},
                      'text': v['text_with_added_words_marked'], 'reading': '', 'pronunciation': '', 'meaning': v['standard_text']})
    extra = os.path.join(runs, run, 'QUESTIONS-EXTRA.json')  # questions a person added for the reviewer after the run
    more = _load(extra)['questions'] if os.path.exists(extra) else []
    opts = question_options(os.path.join(runs, run))
    for q in d.get('questions_for_people', []) + more:
        o = opts.get(q['id'])
        items.append({'id': 'dialect:%s:%s' % (name, q['id']), 'set': name, 'kind': 'question', 'state': 'draft',
                      'where': {'en': '%s, questions' % lang['en'], 'ja': '%s：質問' % lang['ja']},
                      'ref': q_ref(q['ref'], en, ja, passage),
                      'text': q['question'], 'reading': '', 'pronunciation': '', 'meaning': '',
                      # the answers the question names, as a list to pick from on the page; none if the question changed
                      'options': o['options'] if o and o['sha'] == q_sha(q['question']) else []})
    return items, {'run': run, 'name': lang, 'label': d['label'], 'model': d.get('model', ''), 'date': d.get('date', '')}


def withheld(name, runs=os.path.join(HERE, 'pilot', 'runs')):
    """True while the run's own gate holds its hand-over back (run_report.gate): such a set is listed in RUNS but not shown."""
    d = _load(os.path.join(runs, RUNS[name][0], 'HANDOVER.json'))
    return bool(d['withheld'] or d['withheld_because'])


def sets():
    """Everything the verifier page needs for the sets: the items and, per set, what to say above them. A withheld run is left out,
    and comes in by itself once a person has opened its gate."""
    items, about = ui_items(), {'ui': {'name': {'en': 'Japanese screen text', 'ja': '画面の日本語'}}}
    for name in RUNS:
        if withheld(name):
            continue
        its, info = dialect_items(name)
        info['page'] = name in PAGES  # a one-page reading of the draft on the site (scripts/dialect_pages.py)
        items += its
        about[name] = info
    return items, about


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'ui'
    if what == 'ui':
        its = ui_items()
        flagged = [i for i in its if i['check']]
        for i in flagged:
            print(i['id'], '|', i['text'][:60], '|', ' / '.join(c['en'] for c in i['check'])[:160])
        print('%d strings, %d with a finding (register profile: %s)' % (len(its), len(flagged), profile_register()))
    else:
        its, info = dialect_items(what)
        for i in its:
            print(i['id'], '|', i['text'][:70])
        print(len(its), 'items from', info['run'])
