"""Full word study: distribution, forms, same-rendering words."""
import os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, study  # noqa: E402


class Study(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = api.connect()

    def test_skenoo_distribution_and_forms(self):
        s = study.study(self.con, 'G4637')
        self.assertEqual({b['book']: b['count'] for b in s['by_book']}, {'Jhn': 1, 'Rev': 4})
        self.assertEqual(sum(f['count'] for f in s['forms']), 5)
        self.assertEqual(s['forms'][0]['parse']['pos'], 'verb')

    def test_skenoo_same_rendering_includes_katoikeo(self):
        s = study.study(self.con, 'G4637')
        self.assertIn('G2730', [x['strongs'] for x in s['same_rendering']])  # katoikeo, "dwell"
        self.assertTrue(all(x['as'] == 'dwell' for x in s['same_rendering']))

    def test_dikaiosyne_matthew_share(self):
        s = study.study(self.con, 'G1343')
        by = {b['book']: b['count'] for b in s['by_book']}
        self.assertEqual(sum(by.values()), 92)
        self.assertEqual(by['Mat'], 7)
        self.assertEqual(max(by, key=by.get), 'Rom')

    def test_unknown_lemma(self):
        self.assertIsNone(study.study(self.con, 'G9999'))


if __name__ == '__main__':
    unittest.main()
