"""Mix and match on /learn/ (scripts/learn_pairs.py): the verse units of any pair of languages, and the partial Strong's
concordance in data/concordance/."""
import csv, json, os, re, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import learn_pack  # noqa: E402
import learn_pairs  # noqa: E402


def read(*p):
    with open(os.path.join(ROOT, *p), encoding='utf8') as f:
        return f.read()


APP = read('frontends', 'learn', 'index.html')
PV = json.loads(read('frontends', 'learn', 'pair-verses.json'))['texts']
REFS = [r for _, _, rs in learn_pack.EN_UNITS for r in rs]


class TestPairVerses(unittest.TestCase):
    def test_every_unit_verse_in_every_bible(self):
        self.assertEqual(sorted(PV), ['es', 'ja', 'ur', 'zh'])
        for code, T in PV.items():
            self.assertEqual(sorted(T['verses']), sorted(REFS), code)
            self.assertTrue(all(T['verses'][r].strip() for r in REFS), code)

    def test_the_same_reading_as_the_courses(self):
        for code, name in (('es', 'text-spa-pdt.json'), ('zh', 'text-cmn-ccb.json')):
            X = json.loads(read('frontends', 'learn', name))
            for r, t in X['verses'].items():
                self.assertEqual(PV[code]['verses'][r], t, (code, r))
        X = json.loads(read('frontends', 'learn', 'text-cmn-ccb.json'))
        for r, t in X['traditional']['verses'].items():
            self.assertEqual(PV['zh']['traditional']['verses'][r], t, r)

    def test_no_markup_left(self):
        for code, T in PV.items():
            for r, t in T['verses'].items():
                self.assertNotRegex(t, r'\\|\|strong=|  ', (code, r))
        for r, t in PV['zh']['verses'].items():
            self.assertNotIn(' ', t, r)  # Chinese has no spaces


class TestConcordance(unittest.TestCase):
    def setUp(self):
        with open(learn_pairs.CONC_FILE, encoding='utf8') as f:
            self.rows = list(csv.DictReader(f, delimiter='\t'))

    def test_columns_and_verses(self):
        self.assertEqual(list(self.rows[0]), ['ref', 'strong', 'original', 'en', 'es', 'ja', 'zh', 'ur'])
        self.assertEqual({r['ref'] for r in self.rows} - set(REFS), set())
        for r in self.rows:
            self.assertRegex(r['strong'], r'^[GH]\d+$')

    def test_gaps_are_empty_never_guessed(self):
        for k in ('ja', 'zh', 'ur'):  # no Strong's-tagged open text in these languages (data/concordance/README.md)
            self.assertFalse(any(r[k] for r in self.rows), k)

    def test_every_spanish_word_stands_in_its_verse(self):
        for r in self.rows:
            for form in filter(None, (x.strip() for x in r['es'].split('|'))):
                for w in form.split(' '):
                    self.assertIn(w, PV['es']['verses'][r['ref']], (r['ref'], r['strong'], w))

    def test_the_readme_gives_the_coverage(self):
        n, have = learn_pairs.coverage()
        readme = read('data', 'concordance', 'README.md')
        self.assertIn('%d rows' % n, readme)
        for k, v in have.items():
            self.assertIn('| %s | %d |' % (k, v), readme)
        notice = read('NOTICE.md')
        self.assertIn('data/concordance/strongs.tsv', notice)
        self.assertIn('pair-verses.json', notice)
        self.assertIn("partial Strong's concordance", read('frontends', 'home', 'sources.html'))


class TestPairsData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.D = learn_pack.build()
        cls.P = cls.D.get('pairs')

    def test_languages_and_fixed_courses(self):
        if not self.P:
            self.skipTest('a build without the Bible texts')
        codes = [l['language']['code'] for l in self.P['langs']]
        self.assertEqual(codes[:2], ['en', 'ja'])
        for code in self.D['courses']:  # every course of its own is reached from its pair, unchanged
            self.assertEqual(self.P['fixed'][self.D['courses'][code]['for']['code'] + '>' + code], code)
        self.assertEqual(self.P['fixed']['en>ja'], 'ja')
        for l in self.P['langs']:
            self.assertTrue(l['language']['name']['own'], l['language']['code'])

    def test_every_bible_carries_its_credit(self):
        if not self.P:
            self.skipTest('a build without the Bible texts')
        for l in self.P['langs']:
            b = l['bible']
            for k in ('version', 'credit', 'full', 'licence', 'licence_url', 'changes'):
                self.assertTrue(b.get(k), (l['language']['code'], k))
            full = json.dumps(b['full'], ensure_ascii=False)
            if 'Biblica, Inc.' in full:  # Biblica's required lines, wherever its text is shown
                self.assertTrue(b['licence'].startswith('CC BY-SA'))
                self.assertIn('open.bible', full + b['changes']['en'])
                self.assertIn('does not necessarily endorse', b['changes']['en'])
                self.assertIn('Biblica', b['credit']['en'])

    def test_pieces_are_the_verse(self):
        if not self.P:
            self.skipTest('a build without the Bible texts')
        for l in self.P['langs']:
            code, join = l['language']['code'], l['join']
            for r, v in self.P['verses'][code].items():
                self.assertEqual(join.join(p['text'] for p in v['pieces']), v['text'], (code, r))
                if v.get('alt'):
                    self.assertEqual(''.join(p['alt'] for p in v['pieces']), v['alt'], (code, r))

    def test_the_fixed_courses_are_unchanged(self):
        for c in self.D['courses'].values():
            self.assertFalse(any(r['id'].startswith('read-mx-') for r in c['reading']))


class TestPairsApp(unittest.TestCase):
    def test_the_pair_is_in_the_address_and_the_saved_choices(self):
        self.assertIn("sp.get('from'), t = sp && sp.get('to')", APP)
        self.assertIn("localStorage.setItem('ows-learn', JSON.stringify(s))", APP)
        self.assertIn('history.replaceState', APP)
        self.assertIn("if (PAIRS) { P.setup.to = pick.to; save(); pairQuery(pick.from, pick.to); }", APP)  # before the reload

    def test_ids_carry_the_pair(self):
        self.assertIn("var key = 'mx-' + f + '-' + t", APP)
        self.assertIn("id: 'read-' + key + '-' + ref", APP)

    def test_both_bibles_are_credited_on_every_screen(self):
        m = re.search(r"if \(MX\) return '<p class=\"lr-credit[^\n]*\n[^\n]*", APP)
        self.assertTrue(m)
        self.assertIn('CUR.help.credit', m.group(0))
        self.assertIn('licenceLink(CUR.help)', m.group(0))
        self.assertIn('one(CUR.help, false)', APP)  # the help Bible's full credit on the credit screen

    def test_no_draft_label_and_one_line_for_more(self):
        body = APP[APP.index('function mixCourse'):APP.index('function courseOf')]
        self.assertNotIn('stateLabel', body)
        self.assertIn("mixMore: ['More units are coming for this pair.'", APP)


if __name__ == '__main__':
    unittest.main()
