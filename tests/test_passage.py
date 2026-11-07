"""Passage Guide: open cross references, translation notes, BSB text for both testaments, people and places."""
import os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from ows import api, passage  # noqa: E402


class PassageGuide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = api.connect()

    def test_john_1_14_cross_refs_sorted_by_votes_with_text(self):
        g = passage.guide(self.con, 'Jhn.1.14')
        x = g['verses'][0]['xrefs']
        self.assertTrue(x)
        self.assertEqual([a['votes'] for a in x], sorted([a['votes'] for a in x], reverse=True))
        self.assertTrue(all(a['text'] for a in x), [a['ref'] for a in x if not a['text']])
        self.assertEqual(g['verses'][0]['text'], 'The Word became flesh and made His dwelling among us. We have seen His glory, the glory of the one and only Son from the Father, full of grace and truth.')

    def test_old_testament_text_is_present(self):
        row = self.con.execute("SELECT text FROM bsb WHERE book='Gen' AND ch=1 AND vs=1").fetchone()
        self.assertEqual(row[0], 'In the beginning God created the heavens and the earth.')
        self.assertEqual(self.con.execute('SELECT count(*) FROM bsb').fetchone()[0] > 31000, True)

    def test_translation_notes_for_the_word(self):
        g = passage.guide(self.con, 'Jhn.1.14')
        notes = g['verses'][0]['notes']
        self.assertTrue(any('refers to Jesus' in n['note'] for n in notes))
        self.assertFalse(any('**' in n['note'] for n in notes))

    def test_people_and_places_named(self):
        g = passage.guide(self.con, 'Mat.2.1')
        names = {e['name'] for e in g['verses'][0]['named']}
        self.assertTrue({'Jesus', 'Bethlehem', 'Herod', 'Jerusalem'} <= names, names)

    def test_nice_ref(self):
        self.assertEqual(passage.nice_ref('Prov.8.22-Prov.8.30'), 'Proverbs 8:22-30')
        self.assertEqual(passage.nice_ref('Ps.23.1'), 'Psalm 23:1')


if __name__ == '__main__':
    unittest.main()
