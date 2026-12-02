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


class Forms(unittest.TestCase):
    """What a reader of Hebrew asked for on the word study page: one row per form, glosses in English order."""

    def test_cantillation_and_maqqef_do_not_make_a_new_form(self):
        munach, mahpach = 'וַיִּשְׁמַ\u05a3ע', 'וַיִּשְׁמַ\u05a4ע'
        self.assertNotEqual(munach, mahpach)
        self.assertEqual(hebrew.plain_form(munach), hebrew.plain_form(mahpach))
        self.assertEqual(hebrew.plain_form('שִׁמְעוּ\u05be'), 'שִׁמְעוּ')
        self.assertEqual(hebrew.plain_form('בְּ/אָזְנָ\u0591/י'), 'בְּאָזְנָי')  # vowel points and dagesh stay

    def test_glosses_read_in_english_order(self):
        self.assertEqual(hebrew.english_order('in/ ears/ their', 'HR/Ncfdc/Sp3mp'), 'in their ears')
        self.assertEqual(hebrew.english_order('king/ the', 'ANcbsd/Ta'), 'the king')  # the Aramaic article is a suffix
        self.assertEqual(hebrew.english_order('and/ he struck/ him', 'Hc/Vhw3ms/Sp3ms'), 'and he struck him')
        self.assertEqual(hebrew.english_order('to/ them', 'HR/Sp3mp'), 'to them')
        self.assertEqual(hebrew.english_order('in/ [the] ears of', 'HR/Ncfdc'), 'in [the] ears of')


LEX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'frontends', 'hlexicon.json')


@unittest.skipUnless(os.path.exists(LEX), 'run scripts/export_hlexicon.py first')
class Lexicon(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import json
        with open(LEX, encoding='utf8') as f:
            cls.lem = json.load(f)['lemmas']

    def test_forms_are_merged_and_unaccented(self):
        forms = self.lem['H8085G'][4]
        self.assertEqual(len({(g, h) for g, h, _ in forms}), len(forms))
        for _, h, _ in forms:
            self.assertNotRegex(h, '[\u0591-\u05af\u05bd\u05be]')
        self.assertGreaterEqual(forms[0][2], 29)  # "and he heard" was split 17 and 12 by its accent

    def test_a_sense_names_its_word(self):
        e = self.lem['H0241H']  # STEPBible's "hearing" sense of the word for ear
        self.assertEqual(e[1], 'ear: hearing')
        self.assertEqual((e[7], e[8]), ('H:N-F', ['meaning', 'H0241G']))
        self.assertIn('in their ears', [g for g, _, _ in e[4]])  # TAHOT writes it "in/ ears/ their"

    def test_aramaic_is_marked_and_points_to_its_hebrew(self):
        for k in ('H0772G', 'H0778'):  # two Aramaic forms of the Hebrew word for earth, both in Jeremiah 10:11
            e = self.lem[k]
            self.assertTrue(e[7].startswith('A:'), k)
            self.assertEqual(e[8], ['aramaic', 'H0776H'], k)
        self.assertIn(['H0778', 'A'], self.lem['H0776H'][9])
        self.assertTrue(self.lem['H2617A'][7].startswith('H:N'))
        self.assertEqual(self.lem['H2617A'][8], 0)
        self.assertNotIn('H0430G', [k for k, _ in self.lem['H3068G'][9]])  # "a Name of" is not the same word


    def test_root_family_links_noun_and_verb(self):
        # shalom is filed under the root shin-lamed-mem with the verb shalem "be complete" (OSHB lexical index)
        root, words = self.lem['H7965G'][10]
        self.assertEqual(root, '\u05e9\u05c1\u05dc\u05dd')
        self.assertEqual(words[0], ['H7999A', 'verb'])
        self.assertLessEqual(len(words), 8)
        self.assertEqual([p for _, p in words][-1], 'name')  # names come last
        self.assertIn(['H0238', 'verb'], self.lem['H0241H'][10][1])  # ear and the verb "give ear"
        self.assertNotIn('H0241', [k[:5] for k, _ in self.lem['H0241H'][10][1]])  # never the word itself

    def test_root_families_from_the_index(self):
        fam = hebrew.root_families(os.path.join(hebrew.RAW, 'lexicon', 'oshb-lexical-index.xml'))
        self.assertEqual(fam['H7965'], fam['H7999'])
        self.assertEqual(fam['H7999'][1][0], ('H7999', 'verb'))
        self.assertEqual(len({n for n, _ in fam['H7999'][1]}), len(fam['H7999'][1]))
        self.assertEqual(hebrew.root_families('/no/such/file.xml'), {})

if __name__ == '__main__':
    unittest.main()
