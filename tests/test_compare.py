"""Compare Translations: verse text from each translation, alignment through the Greek, and the difference score."""
import glob, json, os, re, shutil, subprocess, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'frontends', 'compare', 'data')
TEMPLATE = os.path.join(ROOT, 'frontends', 'compare', 'template.html')


def chapter(ref):
    with open(os.path.join(DATA, ref + '.json'), encoding='utf8') as f:
        return json.load(f)['v']


def verse(ref, v):
    return [x for x in chapter(ref) if x[0] == v][0]


@unittest.skipUnless(os.path.exists(os.path.join(DATA, 'index.json')), 'run scripts/export_compare.py first')
class Compare(unittest.TestCase):
    def test_new_testament_only_and_complete(self):
        with open(os.path.join(DATA, 'index.json'), encoding='utf8') as f:
            books = json.load(f)
        self.assertEqual(len(books), 27)
        self.assertEqual(sum(b['ch'] for b in books), 260)
        self.assertEqual(len(glob.glob(os.path.join(DATA, '*.json'))) - 1, 260)

    def test_john_1_14_three_translations(self):
        v = verse('Jhn.1', 14)
        self.assertTrue(v[1].startswith('The Word became flesh'))
        self.assertTrue(v[2].startswith('And the Word became flesh and dwelled among us'))
        self.assertTrue(v[3].startswith('The Word became a real human being'))

    def test_skenoo_traced_through_the_greek(self):
        row = [w for w in verse('Jhn.1', 14)[4] if w[1] == 'G4637'][0]
        self.assertEqual(row[:5], ['ἐσκήνωσεν', 'G4637', 'made His dwelling', 'dwelled', 'temporarily lived'])
        self.assertEqual(row[5], 1)

    def test_same_rendering_is_not_flagged(self):
        row = [w for w in verse('Jhn.1', 14)[4] if w[1] == 'G3056'][0]
        self.assertEqual(row[5], 0)

    def test_dikaiosyne_appears_in_matthew_5_6(self):
        self.assertTrue([w for w in verse('Mat.5', 6)[4] if w[1] == 'G1343'])

    def test_no_markup_left_in_any_verse(self):
        for path in glob.glob(os.path.join(DATA, '*.*.json')):
            with open(path, encoding='utf8') as f:
                raw = f.read()
            self.assertNotRegex(raw, r'\\[a-z]|x-occurrence|reftext|\|', path)

    def test_nearly_every_verse_has_all_three(self):
        total = missing = 0
        for path in glob.glob(os.path.join(DATA, '*.*.json')):
            with open(path, encoding='utf8') as f:
                for v in json.load(f)['v']:
                    total += 1
                    missing += 0 if v[1] and v[2] and v[3] else 1
        self.assertLess(missing / total, 0.02, (missing, total))


@unittest.skipUnless(shutil.which('node'), 'node not installed')
class Score(unittest.TestCase):
    def run_js(self, expr):
        with open(TEMPLATE, encoding='utf8') as f:
            s = f.read()
        code = s[s.index('// DIFF-START'):s.index('// DIFF-END')]
        lib = os.path.join(ROOT, 'frontends', 'vendor', 'jsdiff', 'diff.min.js')
        p = subprocess.run(['node', '-e', 'const Diff = require(' + json.dumps(lib) + ');\n' + code + '\nconsole.log(JSON.stringify(' + expr + '))'], capture_output=True, text=True, timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr[:300])
        return json.loads(p.stdout)

    def test_identical_is_zero_and_punctuation_is_ignored(self):
        self.assertEqual(self.run_js('difference("The Word became flesh.", "the word, became flesh").pct'), 0)

    def test_nothing_shared_is_100(self):
        self.assertEqual(self.run_js('difference("alpha beta", "gamma delta").pct'), 100)

    def test_partial_overlap_marks_the_new_words(self):
        r = self.run_js('(d => [d.pct, [...d.kept]])(difference("he made his dwelling among us", "he dwelled among us"))')
        self.assertEqual(r, [40, [0, 2, 3]])  # 3 shared, of 6 and 4 words: 1 - 6/10

    def test_empty_text_has_no_score(self):
        self.assertIsNone(self.run_js('difference("", "words here").pct'))


if __name__ == '__main__':
    unittest.main()
