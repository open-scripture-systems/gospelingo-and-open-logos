"""MTS pilot: stage (a)+(b) builder on a small TAGNT fixture, the render prompt and validator, and the pilot files.

No test calls the Claude API. The fixture (tests/fixtures/tagnt-mini.txt) is a few verses of STEPBible TAGNT,
Tyndale House Cambridge, CC BY 4.0, https://STEPBible.github.io/STEPBible-Data
"""
import glob, json, os, re, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'mts'))
import meaning, render  # noqa: E402

FIXTURE = os.path.join(ROOT, 'tests', 'fixtures')
PILOT = os.path.join(ROOT, 'mts', 'pilot')


class Passage(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(meaning.parse_passage('Mrk.1.1-15'), ('Mrk', (1, 1), (1, 15)))
        self.assertEqual(meaning.parse_passage('Jhn.1.18'), ('Jhn', (1, 18), (1, 18)))
        self.assertEqual(meaning.parse_passage('Mat.4.23-5.2'), ('Mat', (4, 23), (5, 2)))
        for bad in ('Mark 1:1', 'Xyz.1.1', 'Mrk.1.5-3'):
            with self.assertRaises(ValueError):
                meaning.parse_passage(bad)

    def test_morph(self):
        self.assertEqual(meaning.describe_morph('V-AAI-3P'), 'verb, aorist active indicative, third person plural')
        self.assertEqual(meaning.describe_morph('V-PAM-2P'), 'verb, present active imperative, second person plural')
        self.assertEqual(meaning.describe_morph('N-GSM-P'), 'noun, genitive singular masculine, name of a person')
        self.assertEqual(meaning.describe_morph('PRT-N'), 'particle, negative')
        self.assertTrue(meaning.describe_morph('A-NSM-C').endswith('comparative'))
        self.assertIn('participle, nominative singular masculine', meaning.describe_morph('V-PAP-NSM'))


class StageB(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mrk = meaning.build('Mrk.1.1-13', FIXTURE)
        cls.jhn = meaning.build('Jhn.1.18', FIXTURE)
        cls.byz = meaning.build('Jhn.1.18', FIXTURE, base='Byz')

    def verse(self, data, ref):
        return next(v for v in data['verses'] if v['ref'] == ref)

    def test_labels_and_source(self):
        self.assertIn('DRAFT, NOT SCRIPTURE', self.mrk['label'])
        self.assertIn('CC BY 4.0', self.mrk['source'])
        self.assertTrue(self.mrk['base_text'].startswith('NA28'))

    def test_only_fixture_verses(self):
        self.assertEqual([v['ref'] for v in self.mrk['verses']], ['Mrk.1.1', 'Mrk.1.2', 'Mrk.1.6', 'Mrk.1.9', 'Mrk.1.13'])

    def test_word_order_marker_does_not_drop_words(self):
        # TAGNT writes 'NA28»1+...' where word order differs; 'forty' must stay in the base text
        self.assertIn('τεσσεράκοντα', self.verse(self.mrk, 'Mrk.1.13')['stage_a']['base_text'])

    def test_reverse_order_marker_and_kjv_token(self):
        # TAGNT also writes 'TR«4' and an extra 'KJV' token; neither may drop a word or hide a variant
        byz = meaning.build('Mrk.1.9', FIXTURE, base='Byz')['verses'][0]['stage_a']
        self.assertIn('ὑπὸ Ἰωάννου', byz['base_text'])
        by = next(x for x in byz['variants'] if x['greek'] == 'ὑπὸ')
        self.assertEqual(by['word_order_by_edition'], {'TR': '4', 'Byz': '4'})  # as TAGNT writes it
        ho = next(x for x in self.verse(self.mrk, 'Mrk.1.6')['stage_a']['variants'] if x['greek'] == 'ὁ')
        self.assertEqual(ho['missing_from'], ['TR'])
        self.assertNotIn('KJV', ho['editions'])

    def test_variants(self):
        v = self.verse(self.mrk, 'Mrk.1.1')['stage_a']['variants']
        son = next(x for x in v if x['greek'] == 'υἱοῦ')
        self.assertEqual(son['missing_from'], ['SBL', 'WH'])
        v2 = self.verse(self.mrk, 'Mrk.1.2')['stage_a']
        self.assertIn('Ἠσαΐᾳ', v2['base_text'])
        self.assertNotIn('ἔμπροσθέν', v2['base_text'])  # TR/Byz only
        self.assertTrue(any('προφήταις' in x.get('alternative_reading', '') for x in v2['variants']))

    def test_john_1_18_variant_and_base_switch(self):
        na = self.jhn['verses'][0]['stage_a']
        self.assertIn('μονογενὴς θεὸς', na['base_text'])
        self.assertTrue(any('υἱός' in x.get('alternative_reading', '') for x in na['variants']))
        self.assertIn('ὁ μονογενὴς', self.byz['verses'][0]['stage_a']['base_text'])  # article only in Tyn/TR/Byz

    def test_words_carry_sense_grammar_and_origin(self):
        w = self.verse(self.mrk, 'Mrk.1.1')['stage_b']['clauses'][0]['words'][4]
        self.assertEqual((w['lemma'], w['strong'], w['origin']), ('Χριστός', 'G5547', 'auto'))
        self.assertTrue(w['sense'] and w['grammar'])

    def test_clauses_split_at_greek_punctuation(self):
        self.assertEqual(len(self.verse(self.mrk, 'Mrk.1.2')['stage_b']['clauses']), 2)

    def test_checkpoints_and_notes(self):
        b = self.verse(self.mrk, 'Mrk.1.1')['stage_b']
        ids = {c['id'] for c in b['checkpoints']}
        self.assertTrue({'ADD-NOTHING', 'MESSIAH-SON', 'NIC-SON-IS-GOD', 'GOSPEL-KINGDOM'} <= ids)
        christ = [n for n in b['context_notes'] if 'kt/christ' in n['source_id']]
        self.assertEqual(len(christ), 1)
        self.assertIn('Anointed One', christ[0]['note'])
        self.assertEqual((christ[0]['source'], christ[0]['license'], christ[0]['origin']),
                         ('unfoldingWord Translation Words', 'CC BY-SA 4.0', 'sourced'))
        self.assertTrue(all(n['status'] == 'unreviewed' for n in b['context_notes']))
        self.assertIn('CC BY-SA 4.0', self.mrk['context_notes_license'])
        jb = self.jhn['verses'][0]['stage_b']
        self.assertIn('NIC-SON-IS-GOD', {c['id'] for c in jb['checkpoints']})
        self.assertEqual(self.jhn['verses'][0]['human_review']['status'], 'pending')

    def test_missing_data_is_a_clear_error(self):
        with self.assertRaises(FileNotFoundError):
            meaning.build('Mrk.1.1', os.path.join(FIXTURE, 'nowhere'))


class WordOrder(unittest.TestCase):
    """Each edition's own words in its own order (fixture: tests/fixtures/byz-rp2005, Robinson-Pierpont 2005, public
    domain, Mark 1:2 and 1:13 only)."""

    def test_alternative_readings_replace_words_for_that_edition(self):
        byz = meaning.build('Mrk.1.2', FIXTURE, base='Byz')['verses'][0]['stage_a']
        self.assertTrue(byz['base_text'].startswith('Ὡς γέγραπται ἐν τοῖς προφήταις'), byz['base_text'])
        self.assertNotIn('καθὼς', byz['base_text'])
        na = meaning.build('Mrk.1.2', FIXTURE)['verses'][0]['stage_a']
        self.assertTrue(na['base_text'].startswith('καθὼς γέγραπται ἐν τῷ Ἠσαΐᾳ'))
        words = meaning.build('Mrk.1.2', FIXTURE, base='Byz')['verses'][0]['stage_b']['clauses'][0]['words']
        hos = words[0]
        self.assertEqual((hos['greek'], hos['strong'], hos['morph']), ('Ὡς', 'G5613', 'PRT'))

    def test_parse_alternatives(self):
        alts = meaning.parse_alternatives('Ἃ (t=A) x - G0001=PRT in: TR ¦ Β (o=B) y z - G0002=N-NSM in: WH+Byz+KJV')
        self.assertEqual([(a['greek'], a['strong'], a['editions']) for a in alts],
                         [('Ἃ', 'G0001', ['TR']), ('Β', 'G0002', ['WH', 'Byz'])])
        self.assertEqual(meaning.parse_alternatives(''), [])

    def test_byz_order_follows_robinson_pierpont_and_reports_spelling(self):
        v = meaning.build('Mrk.1.13', FIXTURE, base='Byz')['verses'][0]['stage_a']
        self.assertIn('ἡμέρας τεσσεράκοντα', v['base_text'])
        self.assertTrue(v['word_order']['checked'])
        self.assertIn('Robinson-Pierpont 2005', v['word_order']['method'])
        self.assertEqual(v['word_order']['spelling_differences'], [{'tagnt': 'τεσσερακοντα', 'rp2005': 'τεσσαρακοντα'}])

    def test_same_mark_on_every_edition_is_ignored(self):
        # SBLGNT and NA28 read τεσσεράκοντα ἡμέρας; TAGNT marks »1 on all eight editions
        v = meaning.build('Mrk.1.13', FIXTURE)['verses'][0]['stage_a']
        self.assertIn('τεσσεράκοντα ἡμέρας', v['base_text'])
        self.assertIsNone(v['word_order']['checked'])

    def test_displacement_rule(self):
        def w(form, shift=None):
            return {'greek': form, 'editions': ['Byz'], 'edition_shift': {'Byz': shift} if shift else {}}
        # Mark 1:5 shape: '»2' passes two words; '«3' passes two words
        got = meaning.edition_words([w('a'), w('b', 2), w('c'), w('d')], 'Byz')
        self.assertEqual([x['greek'] for x in got], ['a', 'c', 'd', 'b'])
        got = meaning.edition_words([w('a'), w('b'), w('c'), w('d', -3)], 'Byz')
        self.assertEqual([x['greek'] for x in got], ['a', 'd', 'b', 'c'])

    def test_unchecked_order_is_said(self):
        v = meaning.build('Mrk.1.9', FIXTURE, base='Byz')['verses'][0]['stage_a']
        self.assertIs(v['word_order']['checked'], False)

    @unittest.skipUnless(os.path.exists(os.path.join(ROOT, 'data', 'raw', 'byz-rp2005', 'MAR.csv'))
                         and os.path.exists(os.path.join(ROOT, 'data', 'raw', 'sblgnt', 'Mark.txt')),
                         'needs scripts/fetch_data.sh (TAGNT, RP2005, SBLGNT)')
    def test_measured_against_printed_texts(self):
        import check_word_order
        r = check_word_order.measure(os.path.join(ROOT, 'data', 'raw'))
        for ed, floor in (('SBL', 0.995), ('Byz', 0.98)):
            self.assertGreater(r[ed]['same_words'], 2000)
            self.assertGreaterEqual(r[ed]['order_matches'] / r[ed]['same_words'], floor, ed)


class ContextNotes(unittest.TestCase):
    """mts/context_notes.json is built from unfoldingWord TN/TW and MACULA; hand notes are labelled."""
    @classmethod
    def setUpClass(cls):
        cls.data = json.load(open(os.path.join(ROOT, 'mts', 'context_notes.json'), encoding='utf-8'))
        cls.oss = json.load(open(os.path.join(ROOT, 'mts', 'oss_notes.json'), encoding='utf-8'))
        cls.notes = [n for v in cls.data['by_ref'].values() for n in v]

    def test_file_licence_and_attribution(self):
        self.assertEqual(self.data['license'], 'CC BY-SA 4.0')
        text = ' '.join(self.data['attribution'])
        self.assertIn('https://www.unfoldingword.org/utn', text)
        self.assertIn('MACULA Greek Linguistic Datasets, available at https://github.com/Clear-Bible/macula-greek/', text)

    def test_every_note_has_source_and_licence(self):
        sources = {'unfoldingWord Translation Notes', 'unfoldingWord Translation Words',
                   'MACULA Greek (SBLGNT), OSS wording over MACULA data', 'OSS note, not sourced'}
        for n in self.notes:
            self.assertIn(n['source'], sources)
            self.assertIn(n['license'], ('CC BY-SA 4.0', 'CC BY 4.0'))
            self.assertTrue(n['source_id'] and n['note'])

    def test_upstream_commits_and_passages_recorded(self):
        self.assertIn('Jhn.3.16-21', self.data['passages'])
        for name in ('en_tn', 'en_twl', 'en_tw', 'macula-greek'):
            self.assertRegex(self.data['upstream'][name]['commit'], r'^[0-9a-f]{40}$')

    def test_seeker_passage_is_sourced_only(self):
        # John 3:16-21 was added for the Japanese seeker profile from open sources only: no OSS hand notes
        refs = ['Jhn.3.%d' % i for i in range(16, 22)]
        for ref in refs:
            notes = self.data['by_ref'][ref]
            self.assertTrue(notes, ref)
            self.assertNotIn('OSS note, not sourced', {n['source'] for n in notes})
            self.assertTrue(all(n['license'] in ('CC BY-SA 4.0', 'CC BY 4.0') and n['source_id'] for n in notes))
        b = json.load(open(os.path.join(PILOT, 'stage_b', 'Jhn.3.16-21.json'), encoding='utf-8'))
        self.assertEqual([v['ref'] for v in b['verses']], refs)
        self.assertTrue(all(v['human_review']['status'] == 'pending' for v in b['verses']))

    def test_hand_notes_are_labelled_and_few(self):
        oss = [n for n in self.notes if n['source'] == 'OSS note, not sourced']
        self.assertEqual(len(oss), sum(len(v) for v in self.oss['by_ref'].values()))
        self.assertLess(len(oss), len(self.notes) / 10)

    def test_no_louw_nida_fields_copied(self):
        # MACULA's ln and domain fields come from UBS MARBLE ("used with permission"), not under CC BY 4.0.
        for n in self.notes:
            if n['source'].startswith('MACULA'):
                self.assertNotRegex(n['note'] + ' ' + n['source_id'], r'\bln=|domain=|Louw|LN \d')

    def test_builder_helpers(self):
        import build_context_notes as b
        self.assertTrue(b.links_elsewhere('see [6:17](../06/17.md)', 1))
        self.assertTrue(b.links_elsewhere('see [Malachi 3:1](../../mal/03/01.md)', 1))
        self.assertFalse(b.links_elsewhere('see [1:4](../01/04.md)', 1))
        self.assertEqual(b.clean('A **word**\\n[1:1](../01/01.md) \u2013 b \u2014 c'), 'A word 1:1 - b, c')


class Render(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stage_b = meaning.build('Jhn.1.18', FIXTURE)
        cls.profile = json.load(open(os.path.join(ROOT, 'mts', 'profiles', 'en-general.json')))

    def test_prompt_assembly(self):
        system, messages = render.build_messages(self.stage_b, self.profile)
        self.assertIn('Add nothing and take nothing away', system)
        self.assertIn('must never be presented as Scripture', system)
        self.assertTrue(system.startswith('You draft'))
        self.assertNotIn('{{', messages[0]['content'])
        self.assertIn('μονογενὴς', messages[0]['content'])
        self.assertIn('en-general', messages[0]['content'])
        self.assertEqual(render.MODEL, 'claude-opus-5-5')

    def draft(self, text, added, answers=None):
        cps = [c['id'] for c in self.stage_b['verses'][0]['stage_b']['checkpoints']]
        return {'verses': [{'ref': 'Jhn.1.18', 'text': text, 'added': added,
                            'checkpoint_answers': [{'id': c, 'answer': 'x', 'concern': ''} for c in (answers or cps)]}]}

    def test_validate_ok(self):
        self.assertEqual(render.validate(self.draft('He has made [him] known.', ['[him]']), self.stage_b), [])

    def test_validate_catches_unlisted_brackets(self):
        self.assertTrue(render.validate(self.draft('He has made [him] known.', []), self.stage_b))
        self.assertTrue(render.validate(self.draft('神を［明らかに］', []), self.stage_b))

    def test_validate_catches_unanswered_checkpoint_and_dash(self):
        self.assertTrue(render.validate(self.draft('x', [], answers=['ADD-NOTHING']), self.stage_b))
        self.assertTrue(render.validate(self.draft('a \u2014 b', []), self.stage_b))

    def test_parse_json_reply(self):
        self.assertEqual(render.parse_json_reply('```json\n{"a": 1}\n```'), {'a': 1})


class PilotFiles(unittest.TestCase):
    PROFILES = ('en-general', 'ja-seeker')

    def test_jsonl_shape_and_coverage(self):
        for pid in self.PROFILES:
            rows = [json.loads(l) for l in open(os.path.join(PILOT, 'mts-%s.jsonl' % pid), encoding='utf-8')]
            self.assertEqual(len(rows), 37)
            self.assertTrue(all(set(r) <= {'ref', 'text', 'added'} and r['text'].strip() for r in rows))
            self.assertFalse(any(re.search(r'[\[\]［］]', r['text']) for r in rows))
            refs = [r['ref'] for r in rows]
            self.assertEqual(refs[0], 'Luk.1.1')
            self.assertIn('Jhn.1.18', refs)
            self.assertEqual(refs[-1], 'Mrk.1.15')
            marked = [json.loads(l) for l in open(os.path.join(PILOT, 'mts-%s.marked.jsonl' % pid), encoding='utf-8')]
            for r, m in zip(rows, marked):
                inner = [x[1:-1] for x in render.BRACKETS.findall(m['text'])]
                self.assertEqual([r['text'][s:e] for s, e in r.get('added', [])], inner, r['ref'])
            meta = json.load(open(os.path.join(PILOT, 'bench-targets', 'mts-pilot-%s.json' % pid), encoding='utf-8'))
            self.assertEqual((meta['kind'], meta['can_publish_text']), ('mts-draft', False))
            self.assertIn('DRAFT, NOT SCRIPTURE', meta['notes'])

    def test_bb_row_spans(self):
        sys.path.insert(0, PILOT)
        import build_pilot
        self.assertEqual(build_pilot.bb_row('Jhn.1.8', 'not the light, but [he came] to testify'),
                         {'ref': 'Jhn.1.8', 'text': 'not the light, but he came to testify', 'added': [[19, 26]]})
        self.assertEqual(build_pilot.bb_row('Mrk.1.10', '［神の］霊が'), {'ref': 'Mrk.1.10', 'text': '神の霊が', 'added': [[0, 2]]})
        self.assertEqual(build_pilot.bb_row('Jhn.1.1', 'In the beginning'), {'ref': 'Jhn.1.1', 'text': 'In the beginning'})

    def test_drafts_validate_against_stage_b(self):
        for path in glob.glob(os.path.join(PILOT, 'drafts', '*.json')):
            d = json.load(open(path, encoding='utf-8'))
            sb = json.load(open(os.path.join(PILOT, 'stage_b', d['passage'] + '.json'), encoding='utf-8'))
            self.assertEqual(render.validate(d, sb), [], path)
            self.assertIn('DRAFT, NOT SCRIPTURE', d['label'])
            self.assertEqual(d['generated_by']['human_review'], 'pending')

    def test_labels_on_human_facing_files(self):
        for name in ('README.md', 'SIDE-BY-SIDE.md', 'CHECKS.md'):
            text = open(os.path.join(PILOT, name), encoding='utf-8').read()
            self.assertIn('DRAFT, NOT SCRIPTURE', text, name)
        self.assertIn('No Claude API credentials', open(os.path.join(PILOT, 'README.md'), encoding='utf-8').read())

    def test_no_em_or_en_dash_anywhere_in_mts(self):
        for path in glob.glob(os.path.join(ROOT, 'mts', '**', '*'), recursive=True):
            if os.path.isfile(path) and path.endswith(('.py', '.md', '.json', '.jsonl')):
                text = open(path, encoding='utf-8').read()
                self.assertNotIn('\u2014', text, path)
                self.assertNotIn('\u2013', text, path)
                self.assertNotIn('\u2015', text, path)


if __name__ == '__main__':
    unittest.main()
