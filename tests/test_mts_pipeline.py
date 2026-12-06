"""The role pipeline (mts/pipeline.py, mts/roles/): what each role sees, the answer shapes, the log, the script role."""
import copy, json, os, re, sys, tempfile, unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import pipeline as pl  # noqa: E402
import render  # noqa: E402

PASSAGE = 'Jhn.3.16-21'
SB = pl.load(os.path.join(MTS, 'pilot', 'stage_b', PASSAGE + '.Byz.json'))
CTX = pl.load(os.path.join(MTS, 'pilot', 'context', PASSAGE + '.Byz.json'))
TERMS = pl.load(os.path.join(MTS, 'keyterms', 'ja.json'))['terms']
WHEN = '2026-12-04T00:00:00Z'


def fake_draft():
    """A draft with the right shape whose text is only the key-term renderings, as a script test needs no real Japanese."""
    by = {s: t['editions']['ja']['rendering'] for t in TERMS for s in t['strong']}
    verses = []
    for v in SB['verses']:
        occ = {}
        for c in v['stage_b']['clauses']:
            for w in c['words']:
                occ.setdefault(w['strong'], []).append(w)
        tm, words = [], []
        repeated = {e['strong'] for e in CTX['repetition']['lemmas']}
        for s, ws in occ.items():
            if s in by or s in repeated:
                say = by.get(s, '来る')
                tm.append({'strong': s, 'words_in_draft': [say] * len(ws)})
                words += [say] * len(ws)
        links = [{'greek': c['greek'], 'words_in_draft': 'ので'} for c in CTX['connections'] if c['ref'] == v['ref']]
        verses.append({'ref': v['ref'], 'text': '、'.join(words) + 'ので' + '、ない' * sum(len(occ.get(s, [])) for s in pl.NEGATORS) + '。', 'added': [], 'notes': [], 'uncertain': [],
                       'checkpoint_answers': [{'id': c['id'], 'answer': 'kept', 'concern': ''} for c in v['stage_b']['checkpoints']],
                       'term_map': tm, 'links': links, 'dialect_forms': []})
    return {'passage': PASSAGE, 'profile': 'ja-seeker', 'label': 'DRAFT', 'verses': verses}


ANSWERS = {
    'source-reader': {'units': [{'id': 'Jhn.3.16.u1', 'ref': 'Jhn.3.16', 'greek': 'γὰρ', 'meaning': 'for', 'must_keep': ['link']}],
                      'ambiguities': [], 'easily_lost': []},
    'back-translator': {'verses': [{'n': str(i + 1), 'back_translation': 'x', 'unclear_words': []} for i in range(6)],
                        'recognized_the_text': 'yes', 'recognition_note': 'SECRET-BT'},
    'accuracy-checker': {'units': [{'id': 'Jhn.3.16.u1', 'status': 'missing', 'why': 'no for'}], 'added_meaning': [], 'findings': []},
    'doctrine-reader': {'answers': [{'ref': v['ref'], 'checkpoint': c['id'], 'answer': 'kept', 'why': 'w'}
                                    for v in SB['verses'] for c in v['stage_b']['checkpoints']],
                        'not_covered_by_checkpoints': [{'ref': 'Jhn.3.18', 'what': 'judgment'}], 'findings': []},
    'adversarial-reader': {'what_i_understood': 'u', 'findings': []},
}


class Registry(unittest.TestCase):
    def test_every_model_role_has_a_prompt_version_and_stop_rule(self):
        self.assertEqual([r['order'] for r in pl.roles()], list(range(1, len(pl.roles()) + 1)))
        for r in pl.roles():
            self.assertTrue(r['stop_rule'] and r['does'], r['id'])
            if r['kind'] == 'model':
                self.assertTrue(os.path.exists(os.path.join(MTS, 'roles', '%s_v%d.md' % (r['id'], r['version']))), r['id'])

    def test_information_barriers(self):
        by = {r['id']: r for r in pl.roles()}
        self.assertEqual(by['back-translator']['sees'], ['draft_text_only'])
        self.assertEqual(set(by['adversarial-reader']['sees']), {'profile', 'draft_text_only'})
        for r in pl.roles():
            self.assertFalse(set(r['sees']) & set(r['must_not_see']), r['id'])
            if r['kind'] == 'model':  # only the commentary roles read an existing Bible; no translating role does (preface P14)
                self.assertEqual('open_standard_text' in r['sees'], r['product'] == 'commentary', r['id'])

    def test_brief_is_reused_for_another_language(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = os.path.join(d, 'a'), os.path.join(d, 'b')
            pl.new_run(a, PASSAGE, 'ja-seeker')
            pl.prepare(a, 'source-reader')
            self.assertEqual(pl.record(a, 'source-reader', json.dumps(ANSWERS['source-reader']), 'test-model', when=WHEN), [])
            pl.new_run(b, PASSAGE, 'en-general', brief_from=a)
            self.assertEqual(pl.output(b, 'source-reader'), pl.output(a, 'source-reader'))
            self.assertIn('reused from', pl.read_log(b)[0]['note'])
            self.assertEqual(pl.verify(b), [])

    def test_single_prompt_control_stands_in_for_the_drafter(self):
        """The control (mts/control.py) is a variant: another prompt in the drafter's place, without the source brief, logged as such."""
        import control
        spec = pl.variant('single-prompt')
        self.assertEqual(spec['role'], 'drafter')
        self.assertIn('source_brief', spec['must_not_see'])
        self.assertIn('open_standard_text', spec['must_not_see'])
        with tempfile.TemporaryDirectory() as d:
            a, c, f = (os.path.join(d, x) for x in 'acf')
            pl.new_run(a, PASSAGE, 'ja-seeker', decisions='pilot/review/none.jsonl')
            pl.prepare(a, 'source-reader')
            self.assertEqual(pl.record(a, 'source-reader', json.dumps(ANSWERS['source-reader']), 'test-model', when=WHEN), [])
            with self.assertRaises(ValueError):  # a variant stands in for one role only
                pl.new_run(os.path.join(d, 'x'), PASSAGE, 'ja-seeker', variants={'editor': 'single-prompt'})
            pl.new_run(c, PASSAGE, 'ja-seeker', decisions='pilot/review/none.jsonl', brief_from=a, variants={'drafter': 'single-prompt'})
            with open(pl.prepare(c, 'drafter'), encoding='utf-8') as fh:
                text = fh.read()
            self.assertIn('alone', text.split('=== INPUT')[0])
            self.assertNotIn('=== INPUT: source_brief', text)
            self.assertEqual(pl.record(c, 'drafter', json.dumps(fake_draft(), ensure_ascii=False), 'test-model', when=WHEN), [])
            entry = pl.read_log(c)[-1]
            self.assertEqual((entry['variant'], entry['version']), ('single-prompt', spec['version']))
            self.assertEqual(pl.verify(c), [])
            self.assertEqual(pl.changed_since(c), [])
            # the pipeline's final text, copied as a draft to be checked beside the control
            pl.prepare(a, 'drafter')
            self.assertEqual(pl.record(a, 'drafter', json.dumps(fake_draft(), ensure_ascii=False), 'test-model', when=WHEN), [])
            control.final_as_draft(a, f, when=WHEN)
            # a rerun starts from the first draft as it was (mts/pilot/RERUN-V2.md)
            g = os.path.join(d, 'g')
            control.same_draft(a, g, when=WHEN)
            self.assertEqual(pl.output(g, 'drafter'), pl.output(a, 'drafter'))
            self.assertEqual(pl.output(g, 'source-reader'), pl.output(a, 'source-reader'))
            self.assertEqual(pl.verify(g), [])
            self.assertEqual([v['text'] for v in pl.output(f, 'drafter')['verses']], [v['text'] for v in pl.current_verses(a)])
            self.assertEqual(pl.verify(f), [])

    def test_no_role_scores_naturalness(self):
        for r in pl.roles():
            self.assertNotRegex(json.dumps(r['output']), r'score|rating|natural')


class Shapes(unittest.TestCase):
    def test_subset_of_json_schema(self):
        s = {'type': 'object', 'required': ['a'], 'properties': {'a': {'type': 'array', 'items': {'type': 'string', 'enum': ['x']}}}}
        self.assertEqual(pl.shape_problems({'a': ['x']}, s), [])
        self.assertEqual(len(pl.shape_problems({'a': ['y', 3]}, s)), 2)
        self.assertIn('missing "a"', pl.shape_problems({}, s)[0])


class Run(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run = os.path.join(self.tmp.name, 'r')
        pl.new_run(self.run, PASSAGE, 'ja-seeker', decisions='pilot/review/none.jsonl')

    def tearDown(self):
        self.tmp.cleanup()

    def do(self, rid, data):
        pl.prepare(self.run, rid)
        return pl.record(self.run, rid, json.dumps(data, ensure_ascii=False), 'test-model', when=WHEN)

    def through_checks(self):
        self.assertEqual(self.do('source-reader', ANSWERS['source-reader']), [])
        self.assertEqual(self.do('drafter', fake_draft()), [])
        pl.check(self.run)
        for rid in ('back-translator', 'accuracy-checker', 'doctrine-reader', 'adversarial-reader'):
            self.assertEqual(self.do(rid, ANSWERS[rid]), [], rid)

    def prompt(self, rid):
        with open(pl.prompt_path(self.run, rid), encoding='utf-8') as f:
            return f.read()

    def test_whole_run_barriers_log_and_verify(self):
        self.through_checks()
        greek = re.compile(r'[Ͱ-Ͽἀ-῿]{2,}')
        self.assertNotRegex(self.prompt('back-translator'), greek)
        self.assertNotRegex(self.prompt('back-translator'), r'Jhn|John|Jesus|Bible passage|Scripture|profile')
        self.assertNotRegex(self.prompt('adversarial-reader'), greek)
        self.assertNotIn('SECRET-BT', self.prompt('doctrine-reader'))
        ids = [f['finding'] for f in pl.finding_list(self.run)]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn('accuracy-checker-1', ids)
        edits = {'decisions': [{'finding': i, 'decision': 'not-a-problem', 'reason': 'r'} for i in ids],
                 'disagreements': [], 'edits': [], 'revised_verses': []}
        short = copy.deepcopy(edits)
        short['decisions'].pop()
        self.assertIn('without exactly one decision', self.do('editor', short)[0])
        self.assertEqual(pl.record(self.run, 'editor', json.dumps(edits), 'test-model', when=WHEN), [])
        self.assertEqual(pl.verify(self.run), [])
        self.assertEqual(pl.changed_since(self.run), [])
        entries = pl.read_log(self.run)
        self.assertEqual([e['accepted'] for e in entries if e['role'] == 'editor'], [False, True])
        self.assertTrue(all(e['author'] and e['timestamp'] for e in entries))
        with open(pl.output_path(self.run, 'source-reader'), 'a', encoding='utf-8') as f:
            f.write(' ')  # whitespace is the same JSON
        self.assertEqual(pl.verify(self.run), [])
        pl.dump(dict(ANSWERS['source-reader'], ambiguities=[{'ref': 'x', 'greek': 'x', 'readings': []}]), pl.output_path(self.run, 'source-reader'))
        self.assertTrue(any('source-reader' in p for p in pl.verify(self.run)))

    def test_an_answer_is_never_overwritten(self):
        self.assertEqual(self.do('source-reader', ANSWERS['source-reader']), [])
        with self.assertRaises(ValueError):
            self.do('source-reader', ANSWERS['source-reader'])
        with self.assertRaises(ValueError):
            pl.new_run(self.run, PASSAGE, 'ja-seeker')

    def test_bad_answers_are_refused_and_logged(self):
        self.do('source-reader', ANSWERS['source-reader'])
        d = fake_draft()
        d['verses'][0]['notes'] = ['a dash %s here' % pl.DASHES[1]]
        self.assertTrue(any('dash' in p for p in self.do('drafter', d)))
        self.assertFalse(os.path.exists(pl.output_path(self.run, 'drafter')))
        self.assertTrue(pl.record(self.run, 'drafter', 'Here is the draft', 'test-model', when=WHEN))
        self.assertEqual([e['accepted'] for e in pl.read_log(self.run)], [True, False, False])
        self.assertEqual(sorted(os.listdir(os.path.join(self.run, 'refused'))), ['02-drafter-1.txt', '02-drafter-2.txt'])  # nothing disappears

    def man(self):
        return pl.load(os.path.join(self.run, 'run.json'))

    def test_script_role_sees_lost_repetition_and_wrong_terms(self):
        d = fake_draft()
        clean = pl.script_findings(self.run, d['verses'], self.man())
        self.assertEqual(clean['findings'], [])
        self.assertEqual(clean['counts']['key_term_places'], clean['counts']['key_term_places_kept'])
        v = d['verses'][3]  # John 3:19: "loved" becomes "liked"
        v['text'] = v['text'].replace('愛する', '好きだ')
        next(m for m in v['term_map'] if m['strong'] == 'G0025')['words_in_draft'] = ['好きだ']
        got = pl.script_findings(self.run, d['verses'], self.man())['findings']
        self.assertEqual({(f['category'], f['rule']) for f in got}, {('key-term', 'P3'), ('repetition', 'P4')})
        v['links'].pop()
        self.assertIn('links', {f['category'] for f in pl.script_findings(self.run, d['verses'], self.man())['findings']})

    def test_people_outrank_the_draft_and_one_yes_fixes_nothing(self):
        d = fake_draft()
        before = d['verses'][0]['text']
        def says(who, judged, decision, after='', verse=16, was=before):
            return {'contextId': {'reference': {'bookId': 'jhn', 'chapter': 3, 'verse': verse}, 'groupId': 'ja-seeker'}, 'userName': who, 'judged': judged,
                    'decision': decision, 'reason': 'x', 'verseBefore': was, 'verseAfter': after}
        of = lambda *recs: pl.human_decisions(self.man(), list(recs)).get('Jhn.3.16')
        self.assertIsNone(of(says('Ai Suzuki', 'sound', 'change', 'ほかの文'))['fixed'])  # a speaker alone does not fix the meaning
        both = of(says('Ai Suzuki', 'sound', 'change', 'ほかの文'), says('J. Smith', 'meaning', 'accept', 'ほかの文'))
        self.assertEqual((both['fixed'], both['people_disagree']), ('ほかの文', False))
        split = of(says('Ai Suzuki', 'sound', 'change', 'ほかの文'), says('J. Smith', 'meaning', 'accept', '別の文'))
        self.assertEqual((split['fixed'], split['people_disagree']), (None, True))
        later = of(says('Ai Suzuki', 'sound', 'change', 'ほかの文'), says('J. Smith', 'meaning', 'accept', 'ほかの文'), says('Bo Lee', 'meaning', 'reject', was='ほかの文'))
        self.assertEqual((later['fixed'], later['people_disagree']), (None, True))  # a third person's no reopens it; nobody is replaced silently
        new = of(says('Bo Lee', 'meaning', 'reject', was='前の文'), says('Ai Suzuki', 'sound', 'change', '新しい文'), says('J. Smith', 'meaning', 'accept', '新しい文'))
        self.assertEqual((new['fixed'], set(new['rejected'])), ('新しい文', {'前の文', before}))  # whoever changes a wording says no to the old one
        self.assertIn(before, of(says('Ai Suzuki', 'doctrine', 'change', 'ほかの文'))['rejected'])
        self.assertEqual((new['fixed'], '新しい文' in new['rejected']), ('新しい文', False))  # a no is about the words it was said of
        back = of(says('Bo Lee', 'meaning', 'reject', was='前の文'), says('Bo Lee', 'meaning', 'accept', '新しい文'))
        self.assertEqual(back['rejected'], ['前の文'])  # and it is not forgotten when the same person likes the next draft
        with mock.patch.object(pl, 'human_decisions', lambda man: {'Jhn.3.16': both, 'Jhn.3.17': dict(split, rejected=[d['verses'][1]['text']])}):
            got = [(f['ref'], f['category']) for f in pl.script_findings(self.run, d['verses'], self.man())['findings'] if 'human' in f['rule']]
            self.assertIn('ほかの文', pl.inputs(self.run, self.man())['human_decisions']())
        self.assertEqual(sorted(set(got)), [('Jhn.3.16', 'human-decision'), ('Jhn.3.17', 'human-decision'), ('Jhn.3.17', 'people-disagree')])

    def test_dialect_markers_point_and_shared_forms_do_not(self):
        d = fake_draft()
        d['verses'][0]['text'] += 'おるやねん。'
        ref = {'features': [], 'markers': [
            {'id': 'k1', 'kind': 'other-place', 'pattern': 'やねん(?=。)', 'says': 'Kansai', 'source': 's'},
            {'id': 'n1', 'kind': 'shared', 'pattern': 'おる', 'says': 'shared', 'source': 's'}]}
        with mock.patch.object(pl, 'dialect', lambda man: ref):
            r = pl.script_findings(self.run, d['verses'], self.man())
        self.assertEqual([(f['category'], f['draft_words']) for f in r['findings']], [('dialect-other-place', 'やねん')])
        self.assertEqual(r['counts']['dialect_marker_hits'], 1)


if __name__ == '__main__':
    unittest.main()
