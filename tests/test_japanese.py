"""Japanese word study: the seed-glossary matcher, the Japanese texts, and the exported renderings."""
import importlib.util, json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows import japanese as J  # noqa: E402

RAW = os.path.isdir(os.path.join(J.RAW, 'jpnm')) and os.path.exists(os.path.join(J.RAW, 'jpn-kougo', 'jpn-kougo.osis.xml'))
DB = os.path.exists(os.path.join(ROOT, 'data', 'ows.sqlite'))


def script(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, 'scripts', name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class Matcher(unittest.TestCase):
    def test_glossary_parses_and_has_the_key_terms(self):
        g = J.read_glossary()
        for k in ('G2112', 'G0225', 'G0026', 'G2962', 'G3101', 'G4100'):
            self.assertIn(k, g)
        self.assertEqual(J.labels(g['G2112'])[0], 'すぐ')

    def test_longest_string_wins_and_blockers_hold(self):
        son = J.read_glossary()['G5207']
        self.assertEqual(J.find('イエスは弟子たちに言われた。', son), [])  # 弟子 is not 子 'son'
        self.assertEqual([f[0] for f in J.find('あなたはわたしの愛する子', son)], ['子'])
        kingdom = J.read_glossary()['G0932']
        self.assertEqual([f[0] for f in J.find('神の御国が近づいた', kingdom)], ['御国'])  # not 国 as well

    def test_full_width_matches_half_width(self):
        self.assertEqual(J.find('ＡＢＣ', [('abc', ['ABC'])]), [('abc', 'ABC')])

    def test_dash_free(self):
        for p in (J.GLOSSARY, os.path.join(ROOT, 'src', 'ows', 'japanese.py'), os.path.join(ROOT, 'scripts', 'export_japanese.py'),
                  os.path.join(ROOT, 'scripts', 'jpnm_rendering_flags.py')):
            with open(p, encoding='utf-8') as f:
                s = f.read()
            self.assertNotIn(chr(0x2014), s, p)
            self.assertNotIn(chr(0x2013), s, p)


@unittest.skipUnless(RAW, 'Japanese texts not downloaded; run scripts/fetch_data.sh')
class Texts(unittest.TestCase):
    def test_mark_and_john_verses(self):
        t = J.load_texts('Mrk')
        self.assertEqual(len(t['jpnm']), 678)
        self.assertTrue(t['jpnm'][(1, 1)].startswith('神の子イエス・キリストの福音'))
        self.assertTrue(t['kougo'][(1, 1)].startswith('神の子イエス・キリストの福音'))
        self.assertNotIn('\\', ''.join(t['jpnm'].values()))  # no USFM markers left

    @unittest.skipUnless(os.path.isdir(J.BUNGO), '文語訳 module not downloaded')
    def test_bungo_from_the_sword_module(self):
        j = J.sword_nt(J.BUNGO, 'John')
        self.assertEqual(j[(1, 1)], '太初に言あり、言は神と偕にあり、言は神なりき。')
        self.assertIn('獨子', j[(3, 16)])
        self.assertTrue(J.sword_nt(J.BUNGO, 'Mark')[(1, 1)].startswith('神の子イエス、キリストの福音'))


@unittest.skipUnless(RAW and DB, 'texts or data/ows.sqlite missing')
class Export(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = script('export_japanese').build()

    def test_euthys_in_mark(self):
        lem, gloss, refs, flags, rings, entry = self.d['words']['G2112']
        mark = [i for r, i in zip(refs, rings['jpnm'][1]) if r // 1000000 == 1]
        labs = rings['jpnm'][0]
        self.assertGreaterEqual([labs[i] for i in mark if isinstance(i, int) and i >= 0].count('すぐ'), 40)
        i = refs.index(1001023)  # Mark 1:23, the ευθυς the review already asks about
        self.assertEqual(labs[rings['jpnm'][1][i]], 'ちょうどその時')
        self.assertEqual(flags[i], 'n')  # ευθυς at Mark 1:23 is NA28 only in TAGNT

    def test_every_occurrence_has_a_verse(self):
        for k, w in self.d['words'].items():
            for r in w[2]:
                self.assertIn(str(r), self.d['verses'], (k, r))
        self.assertEqual(len(self.d['words']['G4637'][2]), 1)  # σκηνόω in John 1:14 only, of these two books

    def test_unseeded_word_has_verses_but_no_wheel(self):
        self.assertIsNone(self.d['words']['G2532'][4])
        self.assertGreater(len(self.d['words']['G2532'][2]), 500)

    def test_flags_are_few_and_skip_existing_rows(self):
        flags = script('jpnm_rendering_flags')
        rows = flags.flags(self.d, 'MRK')
        self.assertLessEqual(len(rows), 10)
        self.assertNotIn((1, 23), [(r['chapter'], r['verse']) for r in rows if r['strongs'] == 'G2112'])
        for r in rows:
            self.assertEqual(r['confidence'], 'check-with-a-native-reader')
            self.assertTrue(r['auto'])


if __name__ == '__main__':
    unittest.main()
