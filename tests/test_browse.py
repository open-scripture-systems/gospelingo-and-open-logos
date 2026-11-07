"""Bible Browser: combined conditions checked against plain SQL on the same tables; BSB verse text present."""
import os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, browse  # noqa: E402


class Browse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = api.connect()

    def sql_verses(self, where, args=()):
        return {tuple(r) for r in self.con.execute('SELECT DISTINCT w.book, w.ch, w.vs FROM word w ' + where, args)}

    def test_peter_and_jesus_in_same_verse(self):
        r = browse.search(self.con, [{'entity': 'G4074G'}, {'entity': 'G2424G'}])
        ent = 'JOIN entity_name n ON n.strongs = w.strongs WHERE n.entity_id = ?'
        want = self.sql_verses(ent, ('G4074G',)) & self.sql_verses(ent, ('G2424G',))
        self.assertEqual(r['count'], len(want))
        self.assertGreater(r['count'], 30)
        self.assertEqual(sum(b['count'] for b in r['by_book']), r['count'])

    def test_love_as_a_command(self):
        r = browse.search(self.con, [{'lemma': 'G25', 'mood': 'imperative'}])
        want = self.sql_verses("WHERE w.skey = 'G0025' AND w.morph GLOB 'V-*M-*'")
        self.assertEqual(r['count'], len(want))
        self.assertIn('Mat 5:44', [v['ref'] for v in r['verses']])

    def test_verse_text_is_bsb(self):
        r = browse.search(self.con, [{'lemma': 'G25'}, {'lemma': 'G2889'}, {'lemma': 'G2316'}])
        j316 = [v for v in r['verses'] if v['ref'] == 'Jhn 3:16']
        self.assertEqual(len(j316), 1)
        self.assertTrue(j316[0]['text'].startswith('For God so loved the world'))

    def test_jerusalem_with_aorist_passive(self):
        r = browse.search(self.con, [{'entity': 'H3389'}, {'pos': 'verb', 'tense': 'aorist', 'voice': 'passive'}])
        self.assertGreater(r['count'], 0)
        self.assertLessEqual(r['count'], 149)

    def test_needs_a_condition(self):
        with self.assertRaises(ValueError):
            browse.search(self.con, [])
        with self.assertRaises(ValueError):
            browse.search(self.con, [{}])


if __name__ == '__main__':
    unittest.main()
