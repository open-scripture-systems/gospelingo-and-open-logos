"""Hebrew OT from TAHOT: counts checked against the raw TAHOT files, BSB alignment for hesed."""
import os, re, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, hebrew  # noqa: E402


class Hebrew(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = api.connect()

    def test_word_count_matches_tahot(self):
        self.assertEqual(self.con.execute('SELECT count(*) FROM hword').fetchone()[0], 305634)  # 305648 TAHOT rows less 14 empty Qere placeholders with no word
        self.assertEqual(self.con.execute('SELECT count(DISTINCT book) FROM hword').fetchone()[0], 39)

    def test_hesed_count_and_homograph_kept_apart(self):
        s = hebrew.study(self.con, 'H2617A')
        self.assertEqual(s['count'], 245)  # 233 + 6 + 6 second uses in a verse, raw TAHOT column 9
        self.assertEqual(hebrew.study(self.con, 'H2617B')['count'], 2)  # "shame", a different word
        self.assertEqual(re.sub('[\u0591-\u05af]', '', s['lemma']), '\u05d7\u05b6\u05e1\u05b6\u05d3')  # cantillation marks ignored
        self.assertEqual(max(s['by_book'], key=lambda b: b['count'])['book'], 'Psa')

    def test_hesed_bsb_ring(self):
        s = hebrew.study(self.con, 'H2617A')
        bsb = [r for r in s['rings'] if r['version'] == 'BSB'][0]
        self.assertGreater(bsb['aligned'], 220)
        labels = [x['label'] for x in bsb['slices'][:3]]
        self.assertIn('loving devotion', labels)

    def test_hesed_wheel_and_concordance_shape(self):
        w = hebrew.wheel(self.con, 'H2617A')
        self.assertEqual(w['occurrences'], 245)
        bsb = [r for r in w['rings'] if r['version'] == 'BSB'][0]
        self.assertEqual(bsb['slices'][0]['label'], 'loving devotion')
        self.assertTrue(bsb['slices'][0]['forms'])
        occ = hebrew.concordance(self.con, 'H2617A')
        self.assertEqual(len(occ), 245)
        self.assertIn('Exo 34:6', [o['ref'] for o in occ])
        self.assertNotIn('/', occ[0]['greek'])

    def test_genesis_1_1(self):
        w = self.con.execute("SELECT hebrew, key FROM hword WHERE book='Gen' AND ch=1 AND vs=1 ORDER BY wn").fetchall()
        self.assertEqual(len(w), 7)
        self.assertEqual(w[1]['key'], 'H1254A')  # bara, to create


if __name__ == '__main__':
    unittest.main()
