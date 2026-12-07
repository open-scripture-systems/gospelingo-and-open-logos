"""The learning app (frontends/learn, built to /learn/ and /learn/check/): its data is built only from what the repo already
holds, every item says who has checked it, no person's name leaves the build, and every string is in both languages."""
import json, os, re, shutil, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import learn_pack, lesson_pack, site_parts  # noqa: E402

LEARN = os.path.join(ROOT, 'frontends', 'learn')
PACK = lesson_pack.load(lesson_pack.JAPANESE)
CARDS = {c['ref']: c for c in lesson_pack.load(learn_pack.CARDS)['cards']}
DATA = learn_pack.build()


def read(*path):
    with open(os.path.join(ROOT, *path), encoding='utf8') as f:
        return f.read()


APP, CHECK, COMMON = read('frontends', 'learn', 'index.html'), read('frontends', 'learn', 'check.html'), read('frontends', 'learn', 'common.js')
JAPANESE = re.compile('[぀-ヿ㐀-鿿]')
STATES = ('draft', 'review', 'checked')


def marks():
    """Every mark written in a checked_by field, in the cards and in the pack. These are the names that must not leave."""
    out = {c.get('checked_by') for c in CARDS.values()} | {p.get('checked_by') for L in PACK['lessons'] for p in L['phrases']}
    return {m for m in out if m and m.strip()}


def s_tables(page):
    """The two-language table of a page script (var S = { ... };): every ['English', '日本語'] pair in it."""
    table = page[page.index('  var S = {'):]
    table = table[:table.index('\n  };')]
    return re.findall(r"\[\s*('(?:[^'\\]|\\.)*')\s*,\s*('(?:[^'\\]|\\.)*')\s*\]", table)


class TestData(unittest.TestCase):
    def test_the_data_builds_from_the_pack_and_the_cards(self):
        self.assertEqual([r['ref'] for r in DATA['reading']], ['Gen.1.1', 'Rom.6.23', 'Jhn.3.16', 'Mat.6.9'])  # the Gospel in four verses, in this order
        self.assertEqual([L['id'] for L in DATA['speaking']], [L['id'] for L in PACK['lessons']])
        for L, src in zip(DATA['speaking'], PACK['lessons']):  # the pack's content, unchanged
            self.assertEqual([(p['id'], p['text'], p['reading'], p['pronunciation'], p['meaning'], p['parts']) for p in L['phrases']],
                             [(p['id'], p['text'], p['reading'], p['pronunciation'], p['meaning'], p['parts']) for p in src['phrases']])
        self.assertEqual((DATA['name'], DATA['name_ja']), (learn_pack.NAME, learn_pack.NAME_JA))

    def test_the_four_verses_are_the_card_text_exactly(self):
        self.assertEqual(len(DATA['verses']), 4)
        for v in DATA['verses']:
            c = CARDS[v['ref']]
            self.assertEqual(v['text'], ''.join(p['ja'] for p in c['pieces']), v['ref'])
            self.assertEqual([(p['text'], p['reading'], p['meaning']) for p in v['pieces']], [(p['ja'], p['yomi'], p['en']) for p in c['pieces']], v['ref'])
            self.assertEqual([(w['text'], w['reading'], w['meaning']) for w in v['words']], [(w['ja'], w['yomi'], w['en']) for w in c['words']], v['ref'])
            self.assertEqual(v.get('hear'), c.get('hear'), v['ref'])

    def test_the_verse_text_is_the_kougo_text_of_the_data(self):
        """The page says the wording of the Bible verses is unchanged. Two things stand behind that sentence. The test
        above proves only that the pieces of a card join into the card's whole verse. This one compares that verse with the
        Kougo-yaku text in the built workspace data, which comes from the open digitization in data/raw/jpn-kougo
        (seven1m/open-bibles, SOURCES.md). It does not compare with the printed edition; nothing in the repo can."""
        data = os.path.join(ROOT, 'frontends', 'workspace', 'data', 't', 'kougo')
        if not os.path.isdir(data):
            self.skipTest('no built workspace data (frontends/workspace/data is not in git): run scripts/build_workspace.py')
        for v in DATA['verses']:
            book, ch, n = v['ref'].split('.')
            segs = json.loads(read('frontends', 'workspace', 'data', 't', 'kougo', book, ch + '.json'))['v'][n]
            self.assertEqual(v['text'], ''.join(s[0] for s in segs), v['ref'])

    def test_no_page_says_the_verses_are_checked(self):
        note = PACK['review']['note']  # the Bible text sentence is the lesson pack's own, word for word, so the two pages never disagree
        en = note['en'][note['en'].index('The Bible verses are from'):]
        ja = note['ja'][note['ja'].index('聖句は口語訳'):]
        self.assertIn('with the wording unchanged', en)
        self.assertIn(en, APP)
        self.assertIn(ja, APP)
        for src in (APP, CHECK, json.dumps(DATA, ensure_ascii=False), read('scripts', 'learn_pack.py').split('def state(')[0].split('BIBLES = [')[1]):
            for claim in ('are checked by a person', 'checked piece by piece', '人が確認済みです', '人が確かめた'):
                self.assertNotIn(claim, src)

    def test_no_bible_text_is_typed_into_the_app(self):
        for name, src in (('index.html', APP), ('check.html', CHECK), ('common.js', COMMON), ('learn_pack.py', read('scripts', 'learn_pack.py'))):
            for c in CARDS.values():
                self.assertNotIn(''.join(p['ja'] for p in c['pieces'])[:12], src, (name, c['ref']))
        self.assertEqual({b['id'] for b in DATA['bibles'] if b['ready']}, {'kougo'})  # only the text that has checked cards can be picked

    def test_every_lesson_and_item_has_a_state(self):
        for group in (DATA['reading'], DATA['speaking'], DATA['conversations'], DATA['verses'], DATA['items']):
            for x in group:
                self.assertIn(x['state'], STATES, x['id'])
        for v in DATA['verses']:
            for x in v['pieces'] + v['words']:
                self.assertIn(x['state'], STATES, x['id'])
            self.assertEqual(v['state'], 'draft')  # a name in the card's checked_by is not a mark: nothing says what was checked
            self.assertTrue(all(x['state'] == 'draft' for x in v['pieces'] + v['words']), v['ref'])
        self.assertTrue(all(r['state'] == 'draft' for r in DATA['reading']))
        self.assertEqual(sum(1 for i in DATA['items'] if i['state'] == 'checked'), 0)  # nothing in the app is checked today
        self.assertEqual(learn_pack.state('Pat Example'), 'draft')  # whatever a card's checked_by holds, a name changes nothing
        for L, src in zip(DATA['speaking'], PACK['lessons']):
            for p, q in zip(L['phrases'], src['phrases']):
                self.assertEqual(p['state'], learn_pack.state(q['checked_by']), p['id'])
                if not q['checked_by'].strip():
                    self.assertEqual(p['state'], 'draft', p['id'])  # an empty checked_by is a draft
        ids = [i['id'] for i in DATA['items']]
        self.assertEqual(len(ids), len(set(ids)))
        n = sum(len(L['phrases']) for L in PACK['lessons']) + sum(1 + len(v['pieces']) + len(v['words']) for v in DATA['verses']) + len(DATA['conversations'])
        self.assertEqual(len(ids), n)  # the verifier page lists everything

    def test_no_name_leaves_checked_by(self):
        for name in ('Pat Example', 'Pat', 'pat example 1', 'checked', 'yes', 'Speaker One') + tuple(marks()):
            self.assertEqual(learn_pack.state(name), 'draft', 'a personal name or free text is never a mark')
        for role in ('speaker 1', 'reader 12', 'reviewer 3', 'leader 2'):
            self.assertEqual(learn_pack.state(role), 'checked', role)  # a role with a number, as lessons/README.md says
        self.assertEqual(learn_pack.state(''), 'draft')
        self.assertEqual(learn_pack.state('', 'in review'), 'review')
        blob = json.dumps(DATA, ensure_ascii=False)
        self.assertNotIn('checked_by', blob)
        built = learn_pack.fill(APP) + learn_pack.fill(CHECK, 'check')
        for m in marks():
            for part in [m] + m.split():
                self.assertNotIn(part, blob)
                self.assertNotIn(part, built)

    def test_conversations_use_only_phrases_of_the_pack(self):
        ids = {p['id']: L['id'] for L in PACK['lessons'] for p in L['phrases']}
        self.assertTrue(DATA['conversations'])
        for c in DATA['conversations']:
            self.assertEqual(len(c['turns']) % 2, 0, c['id'])
            for k, (who, pid) in enumerate(c['turns']):
                self.assertEqual(who, 'friend' if k % 2 == 0 else 'you', c['id'])  # the friend speaks, the learner replies
                self.assertEqual(ids.get(pid), c['lesson'], (c['id'], pid))
            self.assertTrue(c['title']['en'] and c['title']['ja'])
        src = read('scripts', 'learn_pack.py')
        block = src[src.index('CONVERSATIONS = ['):src.index('# Open-licence Japanese Bibles')]
        self.assertFalse(JAPANESE.search(re.sub(r"'title': \{[^}]*\}", '', block)))  # no Japanese line is written there, only ids

    def test_furigana_reads_as_the_card_says(self):
        self.assertEqual(learn_pack.ruby('愛して下さった。', 'あいしてくださった'), [['愛', 'あい'], ['して', ''], ['下', 'くだ'], ['さった。', '']])
        self.assertIsNone(learn_pack.ruby('こんにちは。', 'こんにちは。'))
        self.assertIsNone(learn_pack.ruby('神', ''))
        for v in DATA['verses']:
            for x in v['pieces'] + v['words']:
                if x['ruby']:
                    self.assertEqual(''.join(b for b, _ in x['ruby']), x['text'])
                    strip = lambda s: ''.join(c for c in learn_pack.hira(s) if c not in learn_pack.PUNCT)
                    self.assertEqual(strip(''.join(r or b for b, r in x['ruby'])), strip(x['reading']), x['text'])

    def test_measures_are_two_lists_and_a_missing_number_is_none(self):
        m = DATA['measures']
        self.assertEqual(set(m) - {'shown', 'text', 'run_date'}, {'natural', 'preserves'})  # two measures, never one score
        for row in m['natural'] + m['preserves']:
            self.assertTrue(row['name']['en'] and row['name']['ja'])
            self.assertTrue(row['value'] is None or (row['value']['en'] and row['value']['ja']))
        bench = json.loads(read('bench', 'text', 'results', 'kougo.json'))
        if bench['dimensions']['faithfulness']['alignment_coverage']['share'] is None:
            self.assertIsNone(m['preserves'][0]['value'])  # shown as "not measured"
        self.assertIs(m['shown'], learn_pack.SHOW_MEASURES)
        self.assertFalse(learn_pack.SHOW_MEASURES)  # the numbers are held back; the Translating screen says so in one line
        self.assertIn("T('mNot')", APP)
        empty = learn_pack.measures(os.path.join(ROOT, 'no-such-file.json'))
        self.assertTrue(all(r['value'] is None for r in empty['natural'] + empty['preserves']))
        for page in (APP, json.dumps(DATA)):
            self.assertNotRegex(page.lower(), r'\baccura')  # never the word "accurate"

    def test_a_build_without_the_kougo_text_keeps_the_phrases(self):
        d = learn_pack.build(verses=False)
        self.assertEqual((d['verses'], d['reading'], d['bible']), ([], [], None))
        self.assertEqual(len(d['speaking']), 5)
        self.assertTrue(all(i['kind'] in ('phrase', 'conversation') for i in d['items']))


class TestPages(unittest.TestCase):
    def test_both_languages_for_every_string(self):
        for name, src in (('index.html', APP), ('check.html', CHECK), ('common.js', COMMON)):
            pairs = s_tables(src)
            self.assertGreater(len(pairs), 15, name)
            for en, ja in pairs:
                if en == "''":
                    continue
                self.assertTrue(JAPANESE.search(ja) or not re.search('[A-Za-z]{3}', ja), (name, en, ja))  # a pair is English, then Japanese
                self.assertFalse(JAPANESE.search(en), (name, en))
        for name, src in (('index.html', APP), ('check.html', CHECK)):
            body = src[src.index('<div class="wrap">'):src.index('<script')]
            self.assertEqual(body.count('class="ows-en"') + body.count('ows-lede ows-en"'), body.count('class="ows-ja"') + body.count('ows-lede ows-ja"'), name)
            for d in (DATA['reading'], DATA['speaking'], DATA['conversations'], DATA['bibles']):
                for x in d:
                    for k in ('title', 'goal', 'note', 'why', 'pray', 'name'):
                        if k in x:
                            self.assertTrue(x[k]['en'] and x[k]['ja'], (x['id'], k))

    def test_pages_have_what_the_design_asks(self):
        for cls in ('ows-tracks', 'ows-steps', 'ows-choice', 'ows-tiles', 'ows-progress', 'ows-meter', 'ows-result'):
            self.assertIn(cls, APP, cls)
        self.assertIn('stateLabel', APP)       # every exercise carries its state
        self.assertIn('./check/?item=', APP)    # and the way to the verifier page at that item
        for word in ('MediaRecorder', 'getUserMedia', 'download'):
            self.assertIn(word, COMMON)
        for needle in ('../languages/nagoya/', '../languages/mikawa/', '../workshop/', 'sRomaji', 'sKana', 'sKanji', '<ruby>', 'localStorage', 'serviceWorker'):
            self.assertIn(needle, APP, needle)
        for needle in ('natural', 'stiff', 'wrong', 'C.recorder({ save: true', 'cannot receive audio', 'not open yet', 'No name is asked', 'will record your address'):
            self.assertIn(needle, CHECK, needle)
        self.assertIn('unreached nations', APP)
        self.assertNotIn('Workshop', APP + CHECK + COMMON)  # the advanced study product is Open Logos in English; みことば工房 stays
        self.assertIn('Open Logos', APP)
        self.assertIn('みことば工房', APP)
        ja = json.loads(read('frontends', 'i18n', 'ja.json'))['text']  # the not-affiliated line by the name is the site's own sentence, in both languages
        line = 'Open Logos is not affiliated with Logos Bible Software or Faithlife. Logos (λόγος) is the Greek word for “word”.'
        self.assertIn("notAff: ['%s', '%s']" % (line, ja[line]), APP)
        for src in (APP, CHECK):  # on a phone the site's Feedback button is in the flow on these pages, never over the lesson
            self.assertIn('html body .owsfb-btn { position: static;', src)
        self.assertIn('position: fixed', read('scripts', 'site_parts.py').split('FEEDBACK = ')[1].split('def feedback(')[0])  # the shared button is unchanged
        for src in (APP, CHECK, COMMON, read('frontends', 'learn', 'sw.js'), read('scripts', 'learn_pack.py')):
            self.assertNotRegex(src, '[%s%s]' % (chr(0x2013), chr(0x2014)))  # no em or en dash
            self.assertNotRegex(src, r'(?i)duolingo|\bhearts?\b|\bleagues?\b|streak|lingot|\bXP\b|\bgems?\b')
            self.assertNotRegex(src, r'https?://(?!open-scripture-systems)')  # no outside service, script or font
            self.assertEqual(re.findall(r'#[0-9a-fA-F]{6}\b', src.replace("'background_color': '#f3f1f1', 'theme_color': '#1f3a5f'", '')), [])  # colors only from the tokens
        self.assertEqual(APP.count("NAME = "), 0)
        self.assertEqual(len(re.findall(r"^NAME = '", read('scripts', 'learn_pack.py'), flags=re.M)), 1)  # the name is written once
        self.assertNotIn(learn_pack.NAME, APP + CHECK + COMMON)  # the pages take it from the build
        man = json.loads(learn_pack.manifest())
        self.assertEqual((man['name'], man['short_name']), (learn_pack.NAME, learn_pack.NAME))
        self.assertIn(learn_pack.NAME, site_parts.TITLE['learn'][0])
        self.assertIn(learn_pack.NAME_JA, site_parts.TITLE['learn'][1])
        self.assertIn(learn_pack.NAME_JA, learn_pack.fill(APP))

    def test_a_browser_driven_by_a_test_never_speaks(self):
        """The one function that speaks, here and in the older lesson player, records the call and returns when the browser is
        driven by automation (navigator.webdriver). The tools' own stub is scripts/quiet_browser.js."""
        guard = 'if (navigator.webdriver) { (window.__spoken = window.__spoken || []).push({ text: text, lang: '
        for name, src in (('common.js', COMMON), ('gospel-japanese', read('frontends', 'gospel-japanese', 'index.html'))):
            self.assertEqual(src.count('new SpeechSynthesisUtterance('), 1, name)  # one place speaks
            fn = src[src.index('function speak(text, slow) {'):src.index('new SpeechSynthesisUtterance(')]
            self.assertIn(guard, fn, name)
            self.assertLess(fn.index(guard), fn.index('synth.cancel()'), name)
            self.assertEqual(src.count('.speak('), 1, name)  # and nothing else calls the speech service
        self.assertNotIn('.play()', APP + CHECK + COMMON)
        quiet = read('scripts', 'quiet_browser.js')
        for needle in ('speechSynthesis.speak = say', 'HTMLMediaElement.prototype.play', '__spoken'):
            self.assertIn(needle, quiet)
        ui = read('scripts', 'ui_check.mjs')  # the site lane's own stub, before any page script
        self.assertIn('Page.addScriptToEvaluateOnNewDocument', ui)
        self.assertIn('s.speak = function', ui)
        self.assertIn('quiet(', read('scripts', 'learn_walk.py'))

    def test_manifest_is_whole_and_agrees_with_the_name_the_icons_and_the_tokens(self):
        import struct
        man = json.loads(learn_pack.manifest())
        self.assertEqual((man['name'], man['short_name']), (learn_pack.NAME, learn_pack.NAME))
        self.assertLessEqual(len(man['short_name']), 12)  # a home screen cuts a longer name
        self.assertEqual((man['id'], man['start_url'], man['scope'], man['display']), ('./', './', './', 'standalone'))  # all inside /learn/
        tokens = read('design', 'tokens.css')
        light = tokens[tokens.index(':root {'):tokens.index('}', tokens.index(':root {'))]
        self.assertEqual(man['background_color'], re.search(r'--paper:\s*(#[0-9a-f]{6})', light).group(1))
        self.assertEqual(man['theme_color'], re.search(r'--brand:\s*(#[0-9a-f]{6})', light).group(1))
        sizes = {}
        for icon in man['icons']:
            self.assertTrue(icon['src'].startswith('./') and icon['type'] == 'image/png', icon)
            name = icon['src'][2:]
            self.assertIn(name, learn_pack.ASSETS)  # the build copies it beside the page
            with open(os.path.join(LEARN, name), 'rb') as f:
                head = f.read(24)
            self.assertEqual(head[:8], b'\x89PNG\r\n\x1a\n', name)
            w, h = struct.unpack('>II', head[16:24])
            self.assertEqual('%dx%d' % (w, h), icon['sizes'], name)  # the file is the size the manifest says
            sizes.setdefault(icon['purpose'], set()).add(icon['sizes'])
        self.assertEqual(sizes['any'], {'192x192', '512x512'})
        self.assertIn('512x512', sizes['maskable'])
        for name in ('apple-touch-icon.png', 'mark.svg', 'mark-dark.svg'):
            self.assertTrue(os.path.exists(os.path.join(LEARN, name)), name)
        for tag in ('<meta name="apple-mobile-web-app-capable" content="yes">', '<meta name="apple-mobile-web-app-title" content="__NAME__">', 'viewport-fit=cover', 'env(safe-area-inset-left'):
            self.assertIn(tag, APP, tag)

    def test_the_worker_keeps_only_the_app_and_has_a_version(self):
        sw = read('frontends', 'learn', 'sw.js')
        self.assertEqual(sw.count("var CACHE = 'ows-learn-__BUILD__';"), 1)  # the build puts a hash of the kept files here
        files = re.findall(r"'(\.\.?/[^']*)'", re.search(r'var FILES = \[(.*?)\];', sw, flags=re.S).group(1))
        outside = [f for f in files if not f.startswith('./')]
        self.assertEqual(outside, ['../i18n/ja.json'])  # the one file outside /learn/: the Japanese strings of the shared header
        for name in ('./', './check/', './wanakana.min.js', './manifest.webmanifest') + tuple('./' + a for a in learn_pack.ASSETS):
            self.assertIn(name, files, name)  # every file the app needs offline is kept from the start
        self.assertIn('url.origin !== self.location.origin', sw)  # nothing from another site is kept
        self.assertIn("url.pathname.indexOf(SCOPE) !== 0 && !strings", sw)  # nothing of the rest of this site but the strings
        self.assertIn("k.indexOf('ows-learn-') === 0 && k !== CACHE", sw)  # an older version's cache is thrown away, and only ours
        self.assertNotIn('scope:', APP)  # the page registers ./sw.js with no wider scope, so the worker stays in /learn/
        self.assertIn("navigator.serviceWorker.register('./sw.js')", APP)
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:  # the version follows the content: change a kept file and it changes
            site = os.path.join(tmp, 'learn')
            os.makedirs(os.path.join(site, 'check')); os.makedirs(os.path.join(tmp, 'i18n'))
            for f in files:
                path = os.path.normpath(os.path.join(site, f, 'index.html' if f.endswith('/') else ''))
                with open(path, 'w', encoding='utf8') as out:
                    out.write('one ' + f)
            first = learn_pack.worker(site)
            self.assertRegex(first, r"var CACHE = 'ows-learn-[0-9a-f]{12}';")
            self.assertEqual(first, learn_pack.worker(site))
            with open(os.path.join(site, 'check', 'index.html'), 'w', encoding='utf8') as out:
                out.write('two')
            self.assertNotEqual(first, learn_pack.worker(site))

    def test_filled_pages_hold_the_data_and_nothing_is_left_to_fill(self):
        for src, page in ((APP, 'app'), (CHECK, 'check')):
            s = learn_pack.fill(src, page)
            self.assertEqual(re.findall(r'__[A-Z_]+__', s), [])
            m = re.search(r'<script id="l[rc]-data" type="application/json">(.*?)</script>', s, flags=re.S)
            d = json.loads(m.group(1).replace('<\\/', '</'))
            self.assertEqual(len(d['items']), len(DATA['items']))
            self.assertIn(learn_pack.NAME, s)
        man = json.loads(learn_pack.manifest())
        self.assertEqual((man['name'], man['start_url'], man['scope']), (learn_pack.NAME, './', './'))  # the app's own folder only

    @unittest.skipUnless(shutil.which('node'), 'node not installed')
    def test_page_scripts_parse(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            n = 0
            for src, page in ((APP, 'app'), (CHECK, 'check')):
                s = learn_pack.fill(src, page)
                for js in re.findall(r'<script>(.*?)</script>', s, flags=re.S):
                    n += 1
                    f = os.path.join(tmp, 's%d.js' % n)
                    with open(f, 'w', encoding='utf8') as out:
                        out.write(js)
                    r = subprocess.run(['node', '--check', f], capture_output=True, text=True)
                    self.assertEqual(r.returncode, 0, r.stderr[:600])
            r = subprocess.run(['node', '--check', os.path.join(LEARN, 'sw.js')], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr[:600])
            self.assertGreaterEqual(n, 5)

    def test_built_pages(self):
        f = os.path.join(ROOT, 'site', 'learn', 'index.html')
        if not os.path.exists(f):
            self.skipTest('no site/ build')
        for folder in ('learn', 'learn/check'):
            s = read('site', folder, 'index.html')
            self.assertEqual(re.findall(r'__[A-Z_]+__', s), [], folder)
            for needle in ('data-ows-controls', 'data-ows-control="big"', 'data-lang="en"', 'data-lang="ja"', '<!-- ows-tokens', '<!-- ows-components'):
                self.assertIn(needle, s, (folder, needle))
            for m in marks():
                self.assertNotIn(m, s, folder)
        s = read('site', 'learn', 'index.html')
        self.assertIn('<link rel="manifest" href="./manifest.webmanifest">', s)
        self.assertNotIn('/site.webmanifest', s)
        self.assertIn('<link rel="apple-touch-icon" href="./apple-touch-icon.png">', s)
        self.assertRegex(read('site', 'learn', 'sw.js'), r"var CACHE = 'ows-learn-[0-9a-f]{12}';")  # the built worker carries its version
        for name in ('manifest.webmanifest', 'sw.js', 'wanakana.min.js') + learn_pack.ASSETS:
            self.assertTrue(os.path.exists(os.path.join(ROOT, 'site', 'learn', name)), name)
        self.assertTrue(os.path.exists(os.path.join(ROOT, 'site', 'ja', 'learn', 'check', 'index.html')))
        links = json.loads(read('links.json'))
        for p in ('learn/', 'learn/check/', 'ja/learn/', 'ja/learn/check/'):
            self.assertNotIn(p, links['not_live_yet'])  # live since the release of 2026-12-07, so the link check reads it


if __name__ == '__main__':
    unittest.main()
