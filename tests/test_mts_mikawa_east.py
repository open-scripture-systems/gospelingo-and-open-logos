"""The East Mikawa reference (mts/dialects/ja-mikawa-east.json), its profile and local guide: sourced, shaped like the West one, and pointing at the right places."""
import json, os, re, sys, unittest

from bench.text.engine import dialect

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import pipeline as pl  # noqa: E402

EAST = dialect.load_dialect('ja-mikawa-east')
WEST = dialect.load_dialect('ja-mikawa-west')
NEW = [os.path.join(MTS, 'dialects', 'ja-mikawa-east.json'), os.path.join(MTS, 'dialects', 'ja-mikawa-east.md'),
       os.path.join(MTS, 'profiles', 'ja-mikawa-east.json')] + [os.path.join(MTS, 'guides', 'ja-mikawa-east.%s.json' % p) for p in ('Jhn.3.14-21', 'Jhn.3.16-21')]


def pointers(t):
    return [(p['marker'], p['form']) for p in dialect.mixing({'Jhn.3.16': {'ref': 'Jhn.3.16', 'text': t}}, EAST)['pointers']]


class Reference(unittest.TestCase):

    def test_same_shape_as_west(self):
        self.assertEqual(set(EAST) - {'confidence_key'}, set(WEST) - {'confidence_key', 'register'})  # West has the register modern mixed (2026-12-10); East has no run with it
        self.assertEqual({k for f in WEST['features'] for k in f} - {'gaj'}, {k for f in EAST['features'] for k in f} - {'gaj'})
        self.assertEqual(EAST['status'], WEST['status'])

    def test_every_claim_has_an_opened_source_with_its_licence(self):
        for key, s in EAST['sources'].items():
            for field in ('name', 'year', 'url', 'read', 'license'):
                self.assertTrue(s.get(field), (key, field))
        used = {s for f in EAST['features'] for s in f['sources']}
        self.assertEqual(used, set(EAST['sources']) - {'WP-O'})  # Osaka is only named by markers
        for f in EAST['features']:
            self.assertIn(f['confidence'][0], EAST['confidence_key'], f['id'])
            if 'GAJ' in f['sources'] and f['confidence'] == 'A':
                self.assertTrue(f.get('gaj'), f['id'])  # an atlas fact names its map

    def test_unsure_features_say_so(self):
        for f in EAST['features']:
            if f['confidence'] in ('I', 'X') or f['confidence'].startswith(('I', 'A for Mikawa')):
                self.assertTrue('unsure' in f['use_in_this_profile'] or f['use_in_this_profile'].startswith(('no', 'possible')), f['id'])

    def test_the_famous_forms_are_not_for_a_statement(self):
        by = {f['id']: f for f in EAST['features']}
        for i in ('E13', 'E14', 'E15', 'E16', 'E17', 'E18', 'E19'):  # ずら, ら, だら, つら, じゃん, のん, のんほい, だに
            self.assertTrue(by[i]['use_in_this_profile'].startswith('no'), i)


class Markers(unittest.TestCase):

    def test_patterns_compile_and_have_sources(self):
        for m in EAST['markers']:
            re.compile(m['pattern'])
            self.assertTrue(m['source'], m['id'])
        re.compile(EAST['negatives'])

    def test_other_places_are_pointed_at(self):
        self.assertEqual(pointers('自分の子をくれてまった。'), [('N1', 'てまった')])
        self.assertEqual(pointers('神さまが行かっせる。'), [('W3', 'かっせる')])
        self.assertEqual(pointers('それは光だなん。'), [('W1', 'なん')])
        self.assertEqual([k for k, _ in pointers('ほんまに信じてしもた。')], ['K4', 'K7'])
        self.assertEqual(pointers('光が来たずら。'), [('C1', 'ずら')])
        self.assertEqual(pointers('寒いのん。'), [('C1', 'のん')])
        self.assertEqual(pointers('神さまがおいでる。'), [('R1', 'おいでる')])

    def test_east_forms_are_not_another_place(self):
        """What West Mikawa calls East (E1 there) is home here, and what the east really says is not counted as mixing."""
        for t in ('早よ起きりゃあ、間に合う。', '行かにゃあならん。', '光のとこに来ん。', '信じとらんもんで、もうさばかれとる。',
                  'いくら？', 'いたずらをした。', '自分の子を与えちゃった。', '神さまがおる。', '高くなる。'):
            self.assertEqual([p for p in pointers(t) if p[0][0] in 'KNW'], [], t)

    def test_west_and_nagoya_drafts(self):
        drafts = os.path.join(MTS, 'pilot', 'drafts')
        west = pl.load(os.path.join(drafts, 'Jhn.3.14-21.ja-mikawa-west.json'))
        nagoya = pl.load(os.path.join(drafts, 'Jhn.3.14-21.ja-nagoya.json'))
        self.assertEqual([p for v in west['verses'] for p in pointers(v['text'])], [])  # every form in it is shared with the east
        self.assertLessEqual({p[0] for v in nagoya['verses'] for p in pointers(v['text'])}, {'N1', 'N2', 'N3', 'N4', 'N5'})  # modern mixed (2026-12-10): few Nagoya-only forms are left, and any found is a Nagoya one

    def test_negatives(self):
        neg = re.compile(EAST['negatives'])
        for t, n in (('来なんだ。', 1), ('起きりゃあせん。', 1), ('信じん者はもうさばかれとる。', 1), ('信じとらん。', 1),
                     ('行かにゃあならん。', 0), ('行かにゃいかん。', 0), ('行かなければならん。', 0), ('光が来た。', 0)):
            self.assertEqual(len(neg.findall(t)), n, t)


class ProfileAndGuide(unittest.TestCase):

    def test_profile(self):
        p = pl.load(os.path.join(MTS, 'profiles', 'ja-mikawa-east.json'))
        w = pl.load(os.path.join(MTS, 'profiles', 'ja-mikawa-west.json'))
        self.assertEqual(set(p), set(w))
        self.assertEqual((p['keyterm_edition'], p['dialect'], p['status']),
                         ('ja-home', 'ja-mikawa-east', 'proposed by a model; a person who grew up with the speech decides'))
        self.assertIn('DRAFT, NOT SCRIPTURE', p['output_label'])
        self.assertIn('っせる', ' '.join(p['never']))

    def test_guides(self):
        for passage in ('Jhn.3.14-21', 'Jhn.3.16-21'):
            g = pl.load(os.path.join(MTS, 'guides', 'ja-mikawa-east.%s.json' % passage))
            self.assertEqual((g['region'], g['passage'], g['id']), ('東三河', passage, 'ja-mikawa-east.' + passage))
            self.assertIn('聖書の訳文ではありません', g['label_ja'])
            for n in g['notes']:
                self.assertTrue(all(s['url'] and s['license'] for s in n['sources']))

    def test_no_dashes(self):
        for path in NEW:
            with open(path, encoding='utf-8') as f:
                text = f.read()
            self.assertFalse(set(text) & {chr(0x2013), chr(0x2014), chr(0x2015)}, path)


if __name__ == '__main__':
    unittest.main()
