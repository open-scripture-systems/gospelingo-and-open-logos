"""Interlinear Reader export: English order, alignment to the original word, and links into Word Study."""
import glob, json, os, re, sqlite3, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'frontends', 'reader', 'data')
DB = os.path.join(ROOT, 'data', 'ows.sqlite')


def chapter(ref):
    with open(os.path.join(DATA, ref + '.json'), encoding='utf8') as f:
        return json.load(f)


def verse(ref, v):
    return dict((x[0], x[1]) for x in chapter(ref)['v'])[v]


def letters(s):
    return re.sub(r'[^a-z]', '', s.lower())


@unittest.skipUnless(os.path.exists(os.path.join(DATA, 'index.json')), 'run scripts/export_reader.py first')
class Reader(unittest.TestCase):
    def test_all_66_books_and_chapter_counts(self):
        with open(os.path.join(DATA, 'index.json'), encoding='utf8') as f:
            books = {b['c']: b for b in json.load(f)}
        self.assertEqual(len(books), 66)
        self.assertEqual((books['Gen']['ch'], books['Psa']['ch'], books['Mat']['ch'], books['Rev']['ch']), (50, 150, 28, 22))
        self.assertEqual((books['Gen']['lang'], books['Jhn']['lang']), ('he', 'el'))
        self.assertEqual(len(glob.glob(os.path.join(DATA, '*.json'))) - 1, sum(b['ch'] for b in books.values()))

    def test_skenoo_in_john_1_14(self):
        hit = [w for w in verse('Jhn.1', 14) if w[4] == 'G4637']
        self.assertEqual(len(hit), 1)
        self.assertIn('made His dwelling', hit[0][0])
        self.assertEqual(hit[0][1], 'ἐσκήνωσεν')

    def test_english_order_is_the_verse_text(self):
        con = sqlite3.connect(DB)
        for book, ref, c, v in [('Jhn', 'Jhn.1', 1, 14), ('Gen', 'Gen.1', 1, 1), ('Psa', 'Psa.23', 23, 1), ('Rom', 'Rom.8', 8, 28)]:
            row = con.execute('select text from bsb where book in (?,?) and ch=? and vs=?', (book, {'Jhn': 'John', 'Gen': 'Gen', 'Psa': 'Ps', 'Rom': 'Rom'}[book], c, v)).fetchone()
            self.assertIsNotNone(row, ref)
            self.assertEqual(letters(' '.join(w[0] for w in verse(ref, v))), letters(row[0]), ref)

    def test_hesed_links_to_hebrew_word_study(self):
        with open(os.path.join(ROOT, 'frontends', 'hlexicon.json'), encoding='utf8') as f:
            lem = json.load(f)['lemmas']
        words = [w for w in verse('Psa.136', 1) if w[4] and w[4].startswith('H2617')]
        self.assertTrue(words)
        self.assertIn(words[0][4], lem)

    def test_no_markup_or_untranslated_rows(self):
        for ref in ['Gen.1', 'Psa.3', 'Deu.32', 'Heb.1', 'Rev.22']:
            for _, rows in chapter(ref)['v']:
                for w in rows:
                    self.assertNotRegex(w[0], r'[<>|{}]|^\.|^-$|vvv', (ref, w))
                    self.assertTrue(w[0] and w[1], (ref, w))

    def test_every_greek_key_is_a_word_study_entry(self):
        with open(os.path.join(ROOT, 'frontends', 'lexicon.json'), encoding='utf8') as f:
            lem = json.load(f)['lemmas']
        keys = {w[4] for _, rows in chapter('Jhn.1')['v'] for w in rows if w[4]}
        self.assertTrue(keys)
        self.assertTrue(keys <= set(lem), keys - set(lem))


if __name__ == '__main__':
    unittest.main()
