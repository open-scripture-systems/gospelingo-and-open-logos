"""Exegetical guide: counts, rare words, repeated words and textual notes, checked against TAGNT rows."""
import os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, guide  # noqa: E402


class Guide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = api.connect()

    def test_lords_prayer_daily_bread_is_rare(self):
        g = guide.guide(self.con, 'Mat.6.9-13')
        rare = {x['strongs']: x['nt_count'] for x in g['rare']}
        self.assertEqual(rare.get('G1967'), 2)  # epiousios: Mat 6:11 and Luk 11:3 only

    def test_john_1_18_son_or_god(self):
        g = guide.guide(self.con, 'Jhn.1.18')
        notes = [n['text'] for n in g['textual_notes']]
        self.assertTrue(any('υἱός' in t for t in notes), notes)
        theos = [w for w in g['verses'][0]['words'] if w['strongs'] == 'G2316' and w['instead']]
        self.assertEqual(len(theos), 1)
        self.assertIn('TR', theos[0]['not_in'])
        added = g['verses'][0]['added_in_other_editions']
        self.assertTrue(any(a['strongs'] == 'G3588' and 'TR' in a['in'] for a in added))

    def test_prologue_repeats_logos(self):
        g = guide.guide(self.con, 'Jhn.1.1-18')
        rep = {x['strongs']: x['passage_count'] for x in g['repeated']}
        self.assertEqual(rep.get('G3056'), 4)
        logos = [w for w in g['verses'][0]['words'] if w['strongs'] == 'G3056'][0]
        self.assertEqual(logos['nt_count'], 330)  # logos in the NA28 NT, per TAGNT

    def test_counts_agree_with_concordance(self):
        g = guide.guide(self.con, 'Jhn.1.14')
        sk = [w for w in g['verses'][0]['words'] if w['strongs'] == 'G4637'][0]
        self.assertEqual(sk['nt_count'], len(api.concordance(self.con, 'G4637')))
        self.assertEqual(sk['book_count'], 1)
        self.assertEqual(sk['renderings']['ULT'], 'dwelled')

    def test_bad_book(self):
        with self.assertRaises(ValueError):
            guide.guide(self.con, 'Xyz.1.1')


if __name__ == '__main__':
    unittest.main()
