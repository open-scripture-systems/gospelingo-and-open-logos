"""The data of the learning app (frontends/learn/index.html, built to /learn/) and of its verifier page (/learn/check/).

Nothing is typed here that exists elsewhere in the repo. The data is put together at build time from:

  the Gospel Japanese pack     frontends/gospel-japanese/lessons.json, through lesson_pack.with_cards (Speaking track)
  the verse cards              frontends/workspace/cards.json (Reading and Translating tracks); the file is not changed
  the Translation Benchmark    bench/text/results/kougo.json (the two measures; a number that is missing is "not measured")

Every lesson and every item carries a state: "draft", "review" or "checked". "checked" needs a mark in checked_by that is a
role with a number ("speaker 1", as lessons/README.md says). A personal name is not a mark: it says nothing about what
was checked, and it never leaves this file. The verse cards carry a name written into the file and no record of what was
checked (text, readings or meanings), so everything made from them is a draft: Reading and Translating are drafts.

    python3 scripts/learn_pack.py     print a count of what the data holds
"""
import hashlib, json, os, re

import check_lessons  # WHO: what counts as a mark in checked_by (a role with a number, lessons/README.md)
import lesson_pack

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The public name, approved by Kentaro on 2026-12-07; he accepts that it may have to change later. One word, capital G
# only. This is the one place the name is written, and the page lives at /learn/, so a change of name is one edit and
# moves no link.
NAME = 'Gospelingo'
NAME_JA = 'ゴスペリンゴ'
CHECK_CONF = os.path.join(ROOT, 'frontends', 'learn', 'check.json')
CARDS = os.path.join(ROOT, 'frontends', 'workspace', 'cards.json')
BENCH = os.path.join(ROOT, 'bench', 'text', 'results', 'kougo.json')
# The two measures are draft numbers about a named translation. The Lab page keeps its own behind a switch
# (bench_section.SHOW_BENCH_RESULTS), his earlier hold. False here too: the Translating screen then says in one line that
# the measures are not shown yet. The ows-meter component stays in the design gallery.
SHOW_MEASURES = False

# Reading, unit 1: the Gospel in four verses, in this order. "why" is the one line under the lesson name; "pray" is the
# one-line prayer prompt at the end of the lesson. Both are the app's own words, not Bible text.
READING = [
    ('Gen.1.1', {'en': 'God made everything.', 'ja': '神がすべてを造られた。'},
     {'en': 'Thank God, in your own words, that he made everything.', 'ja': 'すべてを造られた神に、自分の言葉で感謝しましょう。'}),
    ('Rom.6.23', {'en': 'Sin and the gift.', 'ja': '罪と賜物。'},
     {'en': 'Thank God for his gift: eternal life in Christ Jesus our Lord.', 'ja': '主キリスト・イエスにある永遠のいのちという賜物を、神に感謝しましょう。'}),
    ('Jhn.3.16', {'en': 'The Gospel in one verse.', 'ja': '一節にまとめられた福音。'},
     {'en': 'Pray for one Japanese person by name, that they would believe in the Son.', 'ja': '日本人のだれか一人の名前を挙げて、その人が御子を信じるように祈りましょう。'}),
    ('Mat.6.9', {'en': 'How to pray.', 'ja': '祈り方。'},
     {'en': 'Pray this verse to the Father, slowly, in Japanese.', 'ja': 'この聖句を、天の父に、日本語でゆっくり祈りましょう。'}),
]
# Conversations: the friend's line, then the learner's reply. Only phrases that are already in the pack, by id, so no new
# Japanese is written here. Which lines answer which was arranged for this app and has not been checked by a person.
CONVERSATIONS = [
    {'id': 'meeting', 'lesson': 'hello', 'title': {'en': 'Meeting someone', 'ja': 'はじめて会う'},
     'turns': [['friend', 'konnichiwa'], ['you', 'konnichiwa'], ['friend', 'hajimemashite'], ['you', 'hajimemashite'],
               ['friend', 'onamae'], ['you', 'watashi-wa'], ['friend', 'yoroshiku'], ['you', 'yoroshiku']]},
    {'id': 'who-is-god', 'lesson': 'questions', 'title': {'en': 'Who is God? Who is Jesus?', 'ja': '神さまはだれ？ イエスさまはだれ？'},
     'turns': [['friend', 'kamisama-dare'], ['you', 'tsukutta-kata'], ['friend', 'iesu-dare'], ['you', 'kami-no-ko']]},
]
# Open-licence Japanese Bibles (SOURCES.md). A lesson needs verse cards (word helps), and only the Kougo-yaku has them.
BIBLES = [
    {'id': 'kougo', 'name': {'en': '口語訳 Kougo-yaku', 'ja': '口語訳'}, 'year': '1954/1955', 'ready': True,
     'note': {'en': 'Word helps made, as a draft that no one has checked yet.', 'ja': 'ことばの手引きがあります（下書きで、まだ誰も確認していません）。'}},
    {'id': 'jpnm', 'name': {'en': 'フリーダム・バイブル Freedom Bible', 'ja': 'フリーダム・バイブル'}, 'year': '', 'ready': False,
     'note': {'en': 'Word helps not made yet.', 'ja': 'ことばの手引きがまだありません。'}},
    {'id': 'bungo', 'name': {'en': '文語訳 Bungo-yaku', 'ja': '文語訳'}, 'year': '1917', 'ready': False,
     'note': {'en': 'Word helps not made yet.', 'ja': 'ことばの手引きがまだありません。'}},
]
KANJI = '㐀-鿿々〆'
PUNCT = '、。，．・「」『』？！?!,. 　'


def state(mark, pack_status='draft'):
    """The state of one item from its checked_by mark. Only a role with a number counts ("speaker 1"); a personal name or any
    other text counts as no mark. Only the word leaves; the mark itself does not."""
    if isinstance(mark, str) and check_lessons.WHO.match(mark.strip()):
        return 'checked'
    return 'review' if pack_status in ('review', 'in review') else 'draft'


def hira(s):
    return ''.join(chr(ord(c) - 0x60) if 'ァ' <= c <= 'ヶ' else c for c in s)


def ruby(text, reading):
    """Furigana for a text from its reading: [[base, reading above it or ''], ...]. The kana in the text hold the reading in
    place, so 愛して下さった with あいしてくださった gives 愛 (あい), して, 下 (くだ), さった. None when the text has no kanji, has no
    reading, or the two do not fit (the page then shows the reading on a line of its own)."""
    if not reading or not re.search('[%s]' % KANJI, text):
        return None
    segs = re.findall('[%s]+|[^%s]+' % (KANJI, KANJI), text)
    pat = ''
    for seg in segs:
        if re.match('[%s]' % KANJI, seg):
            pat += '(.+?)'
        else:
            pat += re.escape(hira(''.join(c for c in seg if c not in PUNCT)))
    m = re.match('^' + pat + '$', hira(''.join(c for c in reading if c not in PUNCT)))
    if not m:
        return None
    got, out = iter(m.groups()), []
    for seg in segs:
        out.append([seg, next(got)] if re.match('[%s]' % KANJI, seg) else [seg, ''])
    return out


def dig(d, *keys):
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def measures(path=BENCH):
    """The two measures of section 8 of the design: natural, and preserves the original. Never one score. Each row is a plain
    name and the measured value as text, or None when the benchmark has no number (shown as "not measured")."""
    r = {}
    if SHOW_MEASURES and os.path.exists(path):
        with open(path, encoding='utf8') as f:
            r = json.load(f)
    num = lambda v, fmt: None if v is None else {'en': fmt % v, 'ja': fmt % v}
    pct = lambda v: None if v is None else {'en': '%s%%' % ('%.1f' % (100 * v)).rstrip('0').rstrip('.'), 'ja': '%s%%' % ('%.1f' % (100 * v)).rstrip('0').rstrip('.')}
    sample = dig(r, 'dimensions', 'readability', 'sample', 'all') or {}
    kept, checked = dig(r, 'dimensions', 'original_context', 'context_markers', 'kept'), dig(r, 'dimensions', 'original_context', 'context_markers', 'checked')
    creeds, cross = dig(r, 'dimensions', 'possible_heresy', 'creeds') or {}, dig(r, 'dimensions', 'possible_heresy', 'offense_of_the_cross') or {}
    items, answered = (creeds.get('items') or 0) + (cross.get('items') or 0), (creeds.get('answered') or 0) + (cross.get('answered') or 0)
    rated = None if not items else {'en': '%d of %d rated by people' % (answered, items), 'ja': '%d 件中 %d 件を人が評価' % (items, answered)}
    return {
        'shown': bool(r), 'text': dig(r, 'name'), 'run_date': dig(r, 'run_date'),
        'natural': [
            {'name': {'en': 'Characters a sentence', 'ja': '一文あたりの文字数'}, 'value': num(sample.get('chars_per_sentence'), '%.1f')},
            {'name': {'en': 'Kanji outside the school list', 'ja': '常用漢字表にない漢字'}, 'value': pct(sample.get('non_joyo_kanji_share'))},
            {'name': {'en': 'Classical forms in 100 sentences', 'ja': '100文あたりの文語の形'}, 'value': num(sample.get('classical_markers_per_100_sentences'), '%.1f')},
        ],
        'preserves': [
            {'name': {'en': 'Greek words with a link', 'ja': '対応づけのあるギリシア語の語'}, 'value': pct(dig(r, 'dimensions', 'faithfulness', 'alignment_coverage', 'share'))},
            {'name': {'en': 'Context markers kept', 'ja': '保たれた文脈のしるし'},
             'value': None if kept is None or not checked else {'en': '%d of %d' % (kept, checked), 'ja': '%d 件中 %d 件' % (checked, kept)}},
            {'name': {'en': 'Creed and cross checks', 'ja': '信条と十字架についての確認'}, 'value': rated},
        ],
    }


def build(verses=True):
    """Everything the two pages need, as one dict. verses=False (a build without the Kougo-yaku text) leaves the Bible verses
    out: the Reading and Translating tracks are then empty and say so, and the Speaking track is whole."""
    pack = lesson_pack.with_cards(lesson_pack.load(lesson_pack.JAPANESE))
    status = pack['review']['status']
    lang = pack['language']
    cards = {c['ref']: c for c in lesson_pack.load(CARDS)['cards']}
    by_ref = {v['ref']: v for v in pack.get('verses', [])}
    items = []  # every thing a verifier can look at, in the order of the tracks

    out_verses, reading = [], []
    for ref, why, pray in READING if verses else []:
        v, st = by_ref[ref], state(cards[ref].get('checked_by'))
        pieces = [dict(p, id='piece:%s:%d' % (ref, i + 1), ruby=ruby(p['text'], p['reading']), state=st) for i, p in enumerate(v['pieces'])]
        words = [dict(w, id='%s:%s' % (ref, w['text']), ruby=ruby(w['text'], w['reading']), state=st) for w in v['words']]
        out_verses.append({'id': 'verse:' + ref, 'ref': ref, 'reference': v['reference'], 'text': v['text'], 'pieces': pieces, 'words': words,
                           'hear': v.get('hear'), 'state': st})
        reading.append({'id': 'read-' + ref, 'ref': ref, 'why': why, 'pray': pray, 'state': st})
        where = {'en': 'Reading, ' + v['reference']['en'], 'ja': '読む：' + v['reference']['ja']}
        items.append({'id': 'verse:' + ref, 'kind': 'verse', 'where': where, 'text': v['text'], 'reading': ' '.join(p['reading'] for p in v['pieces']),
                      'pronunciation': ' '.join(p['pronunciation'] for p in v['pieces']), 'meaning': ' '.join(p['meaning'] for p in v['pieces']), 'state': st})
        items += [{'id': p['id'], 'kind': 'piece', 'where': where, 'text': p['text'], 'reading': p['reading'], 'pronunciation': p['pronunciation'],
                   'meaning': p['meaning'], 'state': st} for p in pieces]
        items += [{'id': 'word:' + w['id'], 'kind': 'word', 'where': where, 'text': w['text'], 'reading': w['reading'], 'pronunciation': '',
                   'meaning': w['meaning'], 'state': st} for w in words]

    speaking, phrase_ids = [], {}
    for L in pack['lessons']:
        phrases = []
        for p in L['phrases']:
            st = state(p.get('checked_by'), status)
            q = dict({k: p[k] for k in p if k != 'checked_by'}, ruby=ruby(p['text'], p['reading']), state=st)
            phrases.append(q)
            phrase_ids[p['id']] = L['id']
            items.append({'id': 'phrase:' + p['id'], 'kind': 'phrase', 'where': {'en': 'Speaking, ' + L['title']['en'], 'ja': '話す：' + L['title']['ja']},
                          'text': p['text'], 'reading': p['reading'], 'pronunciation': p['pronunciation'], 'meaning': p['meaning'], 'state': st})
        states = {p['state'] for p in phrases}
        speaking.append({'id': L['id'], 'title': L['title'], 'goal': L['goal'], 'note': L['note'], 'verses': [r for r in L['verses'] if verses],
                         'phrases': phrases, 'state': 'checked' if states == {'checked'} else 'review' if 'draft' not in states else 'draft'})

    conversations = []
    for c in CONVERSATIONS:
        for who, pid in c['turns']:
            assert who in ('friend', 'you') and pid in phrase_ids, (c['id'], who, pid)  # only phrases that are in the pack
        assert c['lesson'] in {L['id'] for L in speaking}, c['id']
        conversations.append(dict(c, state='draft'))  # the arrangement itself has no checked_by yet
        title = next(L['title'] for L in speaking if L['id'] == c['lesson'])
        text = {pid: p for L in speaking for p in L['phrases'] for pid in [p['id']]}
        items.append({'id': 'conversation:' + c['id'], 'kind': 'conversation', 'where': {'en': 'Speaking, ' + title['en'], 'ja': '話す：' + title['ja']},
                      'text': ' / '.join(text[pid]['text'] for _, pid in c['turns']), 'reading': ' / '.join(text[pid]['reading'] for _, pid in c['turns']),
                      'pronunciation': ' / '.join(text[pid]['pronunciation'] for _, pid in c['turns']),
                      'meaning': ' / '.join(text[pid]['meaning'] for _, pid in c['turns']), 'state': 'draft'})

    bible = pack.get('bible') or {}
    return {
        'name': NAME, 'name_ja': NAME_JA, 'old_key': 'ows-' + pack['id'],
        'language': {k: lang[k] for k in ('code', 'name', 'listener', 'direction', 'speech')},
        'bible': {'version': bible.get('version', ''), 'credit': bible.get('credit')} if verses else None,
        'bibles': BIBLES, 'verses': out_verses, 'reading': reading, 'speaking': speaking, 'conversations': conversations,
        'measures': measures(), 'items': items,
    }


def fill(s, page='app', verses=True):
    """A page of the app (frontends/learn/index.html or check.html) with the name, the data, the shared script and, for the
    app, the pack's own pronunciation helper in it."""
    data = build(verses)
    if page == 'check':  # the verifier page needs the items, and where a voice memo can be sent (empty: not open yet)
        conf = lesson_pack.load(CHECK_CONF)
        data = dict({k: data[k] for k in ('name', 'language', 'items')}, voice={'form': conf.get('voice_form', ''), 'entry': conf.get('item_entry', '')})
    with open(os.path.join(ROOT, 'frontends', 'learn', 'common.js'), encoding='utf8') as f:
        common = f.read()
    helper = ''
    if '__PRONOUNCE__' in s:
        pack = lesson_pack.load(lesson_pack.JAPANESE)
        if pack.get('pronounce'):
            with open(os.path.join(os.path.dirname(lesson_pack.JAPANESE), pack['pronounce']), encoding='utf8') as f:
                helper = f.read()
        assert s.count('__PRONOUNCE__') == 1
        s = s.replace('__PRONOUNCE__', helper)
    assert s.count('__DATA__') == 1 and s.count('__COMMON__') == 1
    s = s.replace('__NAME_JA__', NAME_JA).replace('__NAME__', NAME).replace('__COMMON__', common.replace('</', '<\\/'))
    s = s.replace('__DATA__', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    left = re.findall(r'__[A-Z_]+__', s)
    assert not left, left
    return s


def manifest():
    """The web app manifest of /learn/ (installable, opens on its own). The colors are the paper and navy of design/tokens.css;
    the icons are the app's own (the Open Scripture Systems ring with a G), beside the page."""
    icon = lambda size, purpose='any': {'src': './icon-%s.png' % size, 'sizes': '%s' % size.split('-')[0] + 'x' + size.split('-')[0], 'type': 'image/png', 'purpose': purpose}
    return json.dumps({'id': './', 'name': NAME, 'short_name': NAME, 'description': 'Learn to read Scripture and talk about the Gospel in Japanese. Free, no account. A draft.',
                       'start_url': './', 'scope': './', 'display': 'standalone', 'lang': 'en', 'background_color': '#f3f1f1', 'theme_color': '#1f3a5f',
                       'icons': [icon('192'), icon('512'), icon('512-maskable', 'maskable')]}, ensure_ascii=False, indent=1) + '\n'


def worker(site_learn):
    """The service worker for a built site: frontends/learn/sw.js with a version in its cache name. The version is a hash of
    the files the worker keeps (FILES in sw.js), read from the built folder, so every release that changes the app changes
    the worker, and the browser then replaces the whole cache. Call it after both pages are built."""
    with open(os.path.join(ROOT, 'frontends', 'learn', 'sw.js'), encoding='utf8') as f:
        s = f.read()
    assert s.count('__BUILD__') == 1
    files = re.findall(r"'(\.\.?/[^']*)'", re.search(r'var FILES = \[(.*?)\];', s, flags=re.S).group(1))
    h = hashlib.sha256(s.encode())
    for name in files:
        path = os.path.normpath(os.path.join(site_learn, name, 'index.html' if name.endswith('/') else ''))
        with open(path, 'rb') as f:
            h.update(name.encode() + b'\0' + f.read())
    return s.replace('__BUILD__', h.hexdigest()[:12])


# The files that go beside the page: the app's icons and its mark in light and dark.
ASSETS = ('icon-192.png', 'icon-512.png', 'icon-512-maskable.png', 'apple-touch-icon.png', 'mark.svg', 'mark-dark.svg')


if __name__ == '__main__':
    d = build()
    count = lambda st: sum(1 for i in d['items'] if i['state'] == st)
    print('%s: %d verses, %d speaking lessons, %d conversations, %d items (%d checked, %d in review, %d draft)' % (
        d['name'], len(d['verses']), len(d['speaking']), len(d['conversations']), len(d['items']), count('checked'), count('review'), count('draft')))
