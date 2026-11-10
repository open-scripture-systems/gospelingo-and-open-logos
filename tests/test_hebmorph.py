"""Hebrew parsing codes: decoded by the published table, never guessed, and consistent with the database."""
import json, os, sqlite3, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from ows.hebmorph import decode  # noqa: E402

DATA = os.path.join(ROOT, 'frontends', 'highlight', 'data')


class Decode(unittest.TestCase):
    def test_finite_verbs(self):
        self.assertEqual(decode('HVqp3ms'), {'code': 'HVqp3ms', 'pos': 'verb', 'stem': 'qal', 'form': 'perfect',
                                             'person': 'third', 'gender': 'masculine', 'number': 'singular'})
        d = decode('Hc/Vqw3ms')
        self.assertEqual((d['pos'], d['form'], d['prefix']), ('verb', 'sequential imperfect', 'conjunction'))
        self.assertEqual(decode('HVqv2ms')['form'], 'imperative')
        self.assertEqual(decode('HVhj3fs')['stem'], 'hiphil')

    def test_participle_takes_state_not_person(self):
        d = decode('HVqrmsc/Sp1bs')
        self.assertEqual((d['form'], d['kind'], d['gender'], d['number'], d['state'], d['suffix']),
                         ('participle active', 'participle', 'masculine', 'singular', 'construct', 'yes'))
        self.assertNotIn('person', d)

    def test_nouns_and_prefixes(self):
        d = decode('HR/Ncfsa')
        self.assertEqual((d['pos'], d['gender'], d['number'], d['state'], d['prefix']),
                         ('noun', 'feminine', 'singular', 'absolute', 'preposition'))
        self.assertEqual(decode('HNpt'), {'code': 'HNpt', 'pos': 'noun', 'type': 'proper name'})
        self.assertEqual(decode('HC/To')['pos'], 'particle')

    def test_stepbible_additions_follow_its_published_list(self):
        d = decode('HC/VNu3fs')  # Gen 1:9 "and let it appear"
        self.assertEqual((d['form'], d['prefix'], d['person']), ('imperfect after and', 'conjunction', 'third'))
        self.assertEqual(decode('Hc/Vqw3ms')['prefix'], 'conjunction')
        self.assertEqual(decode('HTc')['pos'], 'particle')

    def test_undefined_letters_are_not_guessed(self):
        self.assertEqual(decode('HVNx3fs')['form'], 'other (x)')
        self.assertEqual(decode('HVNx3fs')['stem'], 'niphal')
        self.assertEqual(decode('')['pos'], 'unknown')

    def test_aramaic_uses_the_aramaic_stems(self):
        d = decode('AVqp3ms')
        self.assertEqual((d['language'], d['stem']), ('Aramaic', 'peal'))


@unittest.skipUnless(os.path.exists(os.path.join(DATA, 'Deu.6.json')), 'run scripts/export_lens.py first')
class Chapters(unittest.TestCase):
    def chapter(self, ref):
        with open(os.path.join(DATA, ref + '.json'), encoding='utf8') as f:
            return json.load(f)

    def test_shema_begins_with_an_imperative(self):
        d = self.chapter('Deu.6')
        w = [v for v in d['v'] if v[0] == 'Deu 6:4'][0][1][0]
        self.assertEqual((w[3], d['m'][w[6]]['form']), ('Hear', 'imperative'))

    def test_counts_match_the_database(self):
        con = sqlite3.connect(os.path.join(ROOT, 'data', 'ows.sqlite'))
        for book, ch in (('Gen', 1), ('Psa', 23), ('Dan', 3)):
            d = self.chapter('%s.%d' % (book, ch))
            words = [w for v in d['v'] for w in v[1]]
            self.assertEqual(len(words), con.execute('SELECT COUNT(*) FROM hword WHERE book=? AND ch=?', (book, ch)).fetchone()[0])
            seq = sum(1 for w in words if d['m'][w[6]].get('form') == 'sequential imperfect')
            sql = con.execute("SELECT COUNT(*) FROM hword WHERE book=? AND ch=? AND (morph GLOB '*/V?w*' OR morph GLOB '[HA]V?w*')", (book, ch)).fetchone()[0]
            self.assertEqual(seq, sql, (book, ch))
        self.assertTrue(self.chapter('Gen.1')['he'])

    def test_no_separators_left_in_the_hebrew(self):
        for ref in ('Gen.1', 'Psa.119', 'Mal.4'):
            for v in self.chapter(ref)['v']:
                for w in v[1]:
                    self.assertNotRegex(w[0], r'[/\\\\]', (ref, w[0]))


if __name__ == '__main__':
    unittest.main()
