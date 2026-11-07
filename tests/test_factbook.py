"""Factbook: TIPNR entities joined to TAGNT mentions."""
import os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, factbook  # noqa: E402


class Factbook(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = api.connect()

    def test_jesus_mentions_match_tagnt_tag(self):
        e = factbook.entry(self.con, 'G2424G')
        want = self.con.execute("SELECT count(*) FROM word WHERE strongs IN "
                                "(SELECT strongs FROM entity_name WHERE entity_id = 'G2424G')").fetchone()[0]
        self.assertEqual(e['nt_mentions'], want)
        jesus = self.con.execute("SELECT count(*) FROM word WHERE strongs = 'G2424G'").fetchone()[0]
        self.assertEqual(jesus, 907)  # the name Iesous for Jesus of Nazareth, per TAGNT
        self.assertIn('G2424G', e['nt_names'])
        self.assertEqual(e['kind'], 'person')
        self.assertIn('Mary', e['parents'])

    def test_jerusalem_has_both_greek_spellings_and_coordinates(self):
        ids = factbook.find(self.con, 'Jerusalem', 'place')
        self.assertTrue(ids)
        e = factbook.entry(self.con, ids[0])
        self.assertTrue({'G2414', 'G2419'} <= set(e['nt_names']), e['nt_names'])
        self.assertAlmostEqual(e['lat'], 31.78, places=1)

    def test_peter_is_distinct_from_other_simons(self):
        e = factbook.entry(self.con, 'G4074G')
        self.assertEqual(e['name'], 'Peter')
        self.assertIn('Andrew', e['siblings'])
        self.assertGreater(e['nt_mentions'], 100)
        self.assertEqual(e['refs'][0], 'Mat 4:18')

    def test_unknown(self):
        self.assertIsNone(factbook.entry(self.con, 'G0000X'))


if __name__ == '__main__':
    unittest.main()
