"""The Osaka reference (mts/dialects/ja-osaka.json), its profile and its first run: sourced, shaped like the West Mikawa one,
pointing at the right places, labelled as a draft, and held back by its own gate until a person decides."""
import json, os, re, sys, unittest

from bench.text.engine import dialect

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import pipeline as pl  # noqa: E402

OSAKA = dialect.load_dialect('ja-osaka')
WEST = dialect.load_dialect('ja-mikawa-west')
RUN = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.14-21.ja-osaka')
NEW = [os.path.join(MTS, 'dialects', 'ja-osaka.json'), os.path.join(MTS, 'dialects', 'ja-osaka.md'), os.path.join(MTS, 'profiles', 'ja-osaka.json')]


def pointers(t):
    return [(p['marker'], p['form']) for p in dialect.mixing({'Jhn.3.16': {'ref': 'Jhn.3.16', 'text': t}}, OSAKA)['pointers']]


class Reference(unittest.TestCase):

    def test_same_shape_as_west(self):
        self.assertEqual(set(OSAKA) - {'confidence_key'}, set(WEST) - {'confidence_key'})
        self.assertEqual({k for f in WEST['features'] for k in f} - {'gaj'}, {k for f in OSAKA['features'] for k in f} - {'gaj'})
        self.assertEqual(OSAKA['status'], WEST['status'])

    def test_every_claim_has_a_source_with_its_licence(self):
        for key, s in OSAKA['sources'].items():
            for field in ('name', 'year', 'url', 'read', 'license'):
                self.assertTrue(s.get(field), (key, field))
        used = {s for f in OSAKA['features'] for s in f['sources']}
        self.assertTrue(used <= set(OSAKA['sources']), used - set(OSAKA['sources']))
        for f in OSAKA['features']:
            self.assertIn(f['confidence'][0], OSAKA['confidence_key'], f['id'])
            if 'GAJ' in f['sources'] and f['confidence'] == 'R':
                self.assertTrue(f.get('gaj'), f['id'])  # a relayed atlas fact names its map

    def test_relayed_and_summarised_sources_say_so(self):
        self.assertIn('not opened', OSAKA['sources']['GAJ']['read'])
        for key in ('WP-O', 'WP-K', 'WP-EN'):
            self.assertIn('summarise', OSAKA['sources'][key]['read'], key)

    def test_stage_words_are_not_for_a_statement(self):
        by = {f['id']: f for f in OSAKA['features']}
        for i in ('O13', 'O20', 'O21', 'O22', 'O28', 'O29', 'O30'):  # さかい, なはる, で and わ, やんか, だす, ほんま and おおきに, なんでやねん
            self.assertIn('no', by[i]['use_in_this_profile'], i)
        self.assertTrue(by['O19']['use_in_this_profile'].startswith('yes under register modern mixed, for what God and Jesus do'))  # はる, chosen on 2026-12-10


class Markers(unittest.TestCase):

    def test_patterns_compile_and_have_sources(self):
        for m in OSAKA['markers']:
            re.compile(m['pattern'])
            self.assertTrue(m['source'], m['id'])
        re.compile(OSAKA['negatives'])

    def test_other_places_are_pointed_at(self):
        self.assertEqual(pointers('自分の子をくれてまった。'), [('N1', 'てまった')])
        self.assertEqual(pointers('神さまが行かっせる。'), [('N3', 'かっせる')])
        self.assertEqual(pointers('信じとらん人。'), [('N5', 'とらん')])
        self.assertEqual(pointers('光が来たずら。'), [('M1', 'ずら')])
        self.assertEqual(pointers('光が来たじゃん。'), [('T1', 'じゃん')])
        self.assertEqual(pointers('ほんまに信じた。'), [('C1', 'ほんま')])
        self.assertEqual(pointers('神さまが愛しはった。'), [('R1', 'はった')])

    def test_osaka_forms_are_not_another_place(self):
        for t in ('光や。', '信じへん人は、もうさばかれてるんや。', '光のほうに来えへん。', '上げられなあかん。', 'そやから、愛したんや。',
                  '滅びるんやなくて、いのちを持つためや。', 'わたしにとって大事や。', '受け取った。'):
            self.assertEqual([p for p in pointers(t) if p[0][0] in 'NMTYC'], [], t)

    def test_nagoya_and_mikawa_drafts_are_pointed_at(self):
        drafts = os.path.join(MTS, 'pilot', 'drafts')
        for name, want in (('ja-nagoya', 'N5'), ('ja-mikawa-west', 'N5'), ('ja-mikawa-east', 'N2')):  # the modern mixed drafts keep fewer markers (2026-12-10)
            d = pl.load(os.path.join(drafts, 'Jhn.3.14-21.%s.json' % name))
            self.assertIn(want, {p[0] for v in d['verses'] for p in pointers(v['text'])}, name)

    def test_negatives(self):
        neg = re.compile(OSAKA['negatives'])
        for t, n in (('さばかれへん。', 1), ('信じへん人', 1), ('信じてへんからや。', 1), ('来えへんかった。', 1), ('滅びるんやなくて、', 1),
                     ('滅びるんやのうて、', 1), ('信じん人', 1), ('行かなんだ。', 1), ('上げられなあかん。', 0), ('愛したんや。', 0),
                     ('たいへんや。', 0), ('そやけど、', 0), ('このへんで', 0), ('光が来た。', 0)):
            self.assertEqual(len(neg.findall(t)), n, t)


class ProfileAndRun(unittest.TestCase):

    def test_profile(self):
        p = pl.load(os.path.join(MTS, 'profiles', 'ja-osaka.json'))
        w = pl.load(os.path.join(MTS, 'profiles', 'ja-mikawa-west.json'))
        self.assertEqual(set(p), set(w))
        self.assertEqual((p['keyterm_edition'], p['dialect'], p['status']),
                         ('ja-home', 'ja-osaka', 'proposed by a model; a person who grew up with the speech decides'))
        self.assertIn('DRAFT, NOT SCRIPTURE', p['output_label'])
        self.assertIn('てまった', ' '.join(p['never']))

    def test_run_is_a_labelled_draft_with_its_deviations(self):
        man = pl.load(os.path.join(RUN, 'run.json'))
        self.assertEqual((man['profile'], man['base'], man['open_standard_text'], man['source_brief_from']),
                         ('ja-osaka', 'Byz', 'jpnm', 'pilot/runs/Jhn.3.14-21.ja-nagoya'))
        self.assertIn('DRAFT, NOT SCRIPTURE', man['label'])
        self.assertTrue(man['deviation'])
        self.assertEqual(pl.verify(RUN), [])
        h = pl.load(os.path.join(RUN, 'HANDOVER.json'))
        self.assertTrue(h['human_review'].startswith('none; one wording was chosen by'), h['human_review'])  # the 2026-12-10 decisions (person.json)
        self.assertIn('聖書本文ではありません', h['label']['native'])
        if h['withheld']:  # no verse and no piece of one while its own gate holds it back
            self.assertEqual(h['verses'], [])
        else:
            self.assertTrue(all(v['status'] == 'machine draft, not checked by people' for v in h['verses']))

    def test_runs_in_register_modern_mixed(self):
        for name, open_gate in (('ja-osaka', True), ('ja-nagoya', True), ('ja-mikawa-west', True)):  # Nagoya and Mikawa opened by JUDGED.json on 3:19 (2026-12-10)
            run = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.14-21.%s.modern' % name)
            man = pl.load(os.path.join(run, 'run.json'))
            self.assertEqual((man['profile'], man['base'], man['open_standard_text']), (name, 'SBL', 'jpnm'))
            self.assertIn('modern mixed', man['deviation'][0])
            self.assertEqual(pl.verify(run), [], run)
            self.assertEqual(pl.load(os.path.join(MTS, 'profiles', name + '.json'))['register']['id'], 'modern mixed')
            self.assertEqual(pl.load(os.path.join(MTS, 'dialects', name + '.json'))['register']['id'], 'modern mixed')
            versions = {e['role']: e['version'] for e in pl.read_log(run) if e['accepted']}
            self.assertEqual((versions['drafter'], versions['dialect-checker'], versions['adversarial-reader']), (3, 2, 2))
            self.assertTrue(all(e['author'] in ('claude-opus-5-5', 'mts/pipeline.py') for e in pl.read_log(run) if e['type'] != 'user-edit'))
            h = pl.load(os.path.join(run, 'HANDOVER.json'))
            self.assertEqual(h['withheld'], not open_gate, run)
            self.assertIn('聖書本文ではありません', h['label']['native'])
        text = ' '.join(v['text'] for v in pl.current_verses(os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.14-21.ja-osaka.modern')))
        for want in ('上げられんならん', '遣わしはったのは', '信じへん', 'ほんで'):  # the person's answers of 2026-12-10
            self.assertIn(want, text)
        self.assertNotIn('というのも', text)

    def test_no_dashes(self):
        for path in NEW + [os.path.join(ROOT, 'tests', 'test_mts_osaka.py')]:
            with open(path, encoding='utf-8') as f:
                text = f.read()
            self.assertFalse(set(text) & {chr(0x2013), chr(0x2014), chr(0x2015)}, path)


if __name__ == '__main__':
    unittest.main()
