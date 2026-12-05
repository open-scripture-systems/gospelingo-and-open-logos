"""MTS passage context (stage b2): mts/passage_context.py and the committed file for John 3:16-21."""
import json, os, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import passage_context as pc  # noqa: E402
import render  # noqa: E402

PASSAGE, FRAME = 'Jhn.3.16-21', 'Jhn.2.23-3.15'
FILE = os.path.join(MTS, 'pilot', 'context', PASSAGE + '.json')
RAW = os.path.join(ROOT, 'data', 'raw')


def load(*p):
    with open(os.path.join(MTS, *p), encoding='utf-8') as f:
        return json.load(f)


def with_origin(node, path=''):
    """Yield every dict that is an item in a list of the context file."""
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, list) and v and isinstance(v[0], dict):
                for i, item in enumerate(v):
                    yield '%s/%s[%d]' % (path, k, i), k, item
            yield from with_origin(v, path + '/' + k)


class ContextFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(FILE, encoding='utf-8') as f:
            cls.d = json.load(f)

    def test_labelled_draft(self):
        self.assertIn('DRAFT, NOT SCRIPTURE', self.d['label'])
        self.assertIn('No person has reviewed it', self.d['label'])

    def test_every_item_has_origin_and_licence(self):
        n = 0
        for path, key, item in with_origin(self.d):
            if key in ('links', 'words', 'people_places_groups') and 'origin' not in item:
                continue  # the list they stand in carries the origin (checked below)
            self.assertIn(item.get('origin'), ('auto', 'sourced'), path)
            self.assertTrue(item.get('source') and item.get('license'), path)
            n += 1
        self.assertGreater(n, 60)
        self.assertEqual(self.d['style']['origin'], 'auto')

    def test_no_text_from_the_language_model_part_of_tipnr(self):
        for e in self.d['scene']['people_places_groups']:
            self.assertFalse({'what', 'brief', 'short', 'article'} & set(e))
        self.assertNotIn('legalis', json.dumps(self.d))

    def test_repetition_is_counted_from_the_greek(self):
        c = {e['lemma']: e for e in self.d['repetition']['lemmas']}
        self.assertEqual((c['κόσμος']['count'], c['φῶς']['count'], c['πιστεύω']['count']), (5, 5, 4))
        self.assertEqual(sorted(c['ἀγαπάω']['refs']), ['Jhn.3.16', 'Jhn.3.19'])
        fam = {f['root']: f['lemmas'] for f in self.d['repetition']['families']}
        self.assertEqual(fam['κρίνω'], ['κρίνω', 'κρίσις'])

    def test_scene_comes_from_the_frame(self):
        self.assertEqual([t['meaning'] for t in self.d['scene']['time_words']], ['Passover', 'feast', 'night'])
        self.assertIn('Νικόδημος', [p['greek'] for p in self.d['scene']['people_places_groups']])
        self.assertEqual(self.d['frame'], FRAME)

    def test_who_speaks_is_shown_where_texts_differ(self):
        e = {x['text']: (x['passage_starts_inside_a_quotation'], x['quotation_closes_at']) for x in self.d['speech']['editions']}
        self.assertEqual(e['web'], (True, 'Jhn.3.21'))
        self.assertEqual(e['kougo'], (False, None))

    def test_no_local_information_and_no_louw_nida(self):
        self.assertEqual(self.d['reader_local_context']['items'], [])
        self.assertIn('never into the text', self.d['reader_local_context']['rule'])
        self.assertNotIn('Louw', json.dumps(self.d))

    @unittest.skipUnless(os.path.exists(os.path.join(RAW, 'mts-pinned', 'tq_JHN.tsv'))
                         and os.path.exists(os.path.join(RAW, 'lexicon', 'tbesg.txt'))
                         and os.path.exists(os.path.join(ROOT, 'data', 'bench-texts', 'kougo.jsonl')), 'needs scripts/fetch_data.sh')
    def test_rebuild_gives_the_committed_file(self):
        again = pc.build(PASSAGE, FRAME)
        for k in self.d:
            if k != 'cross_references':  # votes change upstream
                self.assertEqual(json.loads(json.dumps(again[k])), self.d[k], k)


class Helpers(unittest.TestCase):
    def test_frame_must_come_before_the_passage(self):
        with self.assertRaises(ValueError):
            pc.build('Jhn.3.16-21', 'Jhn.3.17-18')

    def test_log_likelihood_is_zero_for_equal_rates_and_grows(self):
        self.assertAlmostEqual(pc.log_likelihood(10, 100, 1000, 10000), 0)
        self.assertGreater(pc.log_likelihood(30, 100, 1000, 10000), 10.83)

    def test_intro_sections(self):
        got = pc.intro_sections('# T\\n\\n## Part 1\\n\\n### What is it?\\n\\nA **book**.\\n\\n### Empty\\n\\n')
        self.assertEqual(got, [('What is it?', 'A book.')])

    def test_speech_reads_marks_only(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'jpnm.jsonl'), 'w', encoding='utf-8') as f:
                for r in ({'ref': 'Jhn.3.1', 'text': '「はい'}, {'ref': 'Jhn.3.2', 'text': 'いいえ」。「また'}):
                    f.write(json.dumps(r) + '\n')
            e = pc.speech(d, 'Jhn', (3, 2), (3, 2))['editions']
        self.assertEqual([(x['passage_starts_inside_a_quotation'], x['quotation_closes_at']) for x in e], [(True, 'Jhn.3.2')])


class Prompt2(unittest.TestCase):
    def setUp(self):
        self.sb, self.ctx = load('pilot', 'stage_b', PASSAGE + '.json'), load('pilot', 'context', PASSAGE + '.json')
        self.profile = load('profiles', 'ja-seeker.json')

    def test_context_and_terms_reach_the_prompt(self):
        terms = render.key_terms(self.profile, self.sb)
        self.assertIn('さばく', [t['rendering'] for t in terms])
        system, msg = render.build_messages(self.sb, self.profile, context=self.ctx, keyterms=terms)
        self.assertIn('Repetition:', system)
        self.assertIn('repeated_words', msg[0]['content'])
        self.assertIn('さばく', msg[0]['content'])
        self.assertNotIn('{{', msg[0]['content'])

    def test_without_context_the_old_prompt_is_unchanged(self):
        system, msg = render.build_messages(self.sb, self.profile)
        self.assertNotIn('Repetition:', system)
        self.assertNotIn('repeated_words', msg[0]['content'])


if __name__ == '__main__':
    unittest.main()
