"""The translators' preface (mts/TRANSLATORS-PREFACE.md) and the key-term list it points to."""
import glob, json, os, re, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')


def read(*p):
    with open(os.path.join(MTS, *p), encoding='utf-8') as f:
        return f.read()


class Preface(unittest.TestCase):
    def setUp(self):
        self.text = read('TRANSLATORS-PREFACE.md')

    def test_says_it_is_a_draft_nobody_approved(self):
        self.assertIn('No person has approved it yet', self.text)
        self.assertIn('It is not Scripture', self.text)

    def test_every_open_choice_has_a_recommendation(self):
        rows = re.findall(r'^\| (Q\d+) \| ([^|]+) \| ([^|]+) \|$', self.text, re.M)
        self.assertEqual([r[0] for r in rows], ['Q%d' % i for i in range(1, 15)])
        for q, question, rec in rows:
            self.assertIn('?', question, q)
            self.assertGreater(len(rec.strip()), 20, q)
        for q in re.findall(r'Open: (Q\d+)', self.text):
            self.assertIn(q, [r[0] for r in rows])

    def test_rules_are_numbered_once(self):
        self.assertEqual(re.findall(r'^\*\*(P\d+)\.', self.text, re.M), ['P%d' % i for i in range(1, 15)])
        self.assertEqual(re.findall(r'^- \*\*(D\d+)\.', self.text, re.M), ['D%d' % i for i in range(1, 6)])


class KeyTerms(unittest.TestCase):
    FILE = 'ja.json'

    def setUp(self):
        self.data = json.loads(read('keyterms', self.FILE))

    def test_shape_and_status(self):
        self.assertIn('decided only where its own status says so', self.data['status'])
        said = {t['lemma'] for t in self.data['terms'] if 'decided by' in t['status']}
        self.assertEqual(said, {'πονηρός'})  # every other term is still a proposal
        preface = read('TRANSLATORS-PREFACE.md')
        seen = set()
        for t in self.data['terms']:
            self.assertEqual(set(t['editions']), set(self.data['editions']))
            for s in t['strong']:
                self.assertRegex(s, r'^G\d{4}$')
                self.assertNotIn(s, seen, 'one rendering per Greek term')
                seen.add(s)
            for e in t['editions'].values():
                self.assertRegex(e['rendering'], e['match'])
            self.assertTrue(t['reason'] and t['reason_dialect'])
            if 'open_question' in t:
                self.assertTrue('| %s |' % t['open_question'] in preface or t['open_question'] in self.data.get('open_questions', {}))

    def test_terms_exist_in_the_passage_they_are_for(self):
        strongs = set()
        for p in self.data['scope']:
            sb = json.loads(read('pilot', 'stage_b', p + '.json'))
            strongs |= {w['strong'] for v in sb['verses'] for c in v['stage_b']['clauses'] for w in c['words']}
        for t in self.data['terms']:
            self.assertTrue(set(t['strong']) & strongs, t['lemma'])

    def test_preface_counts_match_the_greek(self):
        from collections import Counter
        sb = json.loads(read('pilot', 'stage_b', 'Jhn.3.16-21.json'))
        n = Counter(w['strong'] for v in sb['verses'] for c in v['stage_b']['clauses'] for w in c['words'])
        self.assertEqual((n['G2889'], n['G5457'], n['G2919'] + n['G2920'], n['G0025']), (5, 5, 4, 2))


if __name__ == '__main__':
    unittest.main()
