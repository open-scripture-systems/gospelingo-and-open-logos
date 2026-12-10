"""The Nagoya pilot (mts/pilot/runs, mts/dialects, mts/guides) and what is made from a run: report, gate, USFM, family pages, commentary."""
import copy, json, os, sys, tempfile, unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import pipeline as pl  # noqa: E402

PASSAGE = 'Jhn.3.16-21'
SB = pl.load(os.path.join(MTS, 'pilot', 'stage_b', PASSAGE + '.Byz.json'))
CTX = pl.load(os.path.join(MTS, 'pilot', 'context', PASSAGE + '.Byz.json'))
WHEN = '2026-12-04T00:00:00Z'


class Files(unittest.TestCase):
    """The dialect files, profiles and local guides say what they are, and every claim has a source."""

    def test_dialect_files(self):
        import re
        for name in sorted(os.listdir(os.path.join(MTS, 'dialects'))):
            if not name.endswith('.json') or name.startswith('family'):
                continue
            d = pl.load(os.path.join(MTS, 'dialects', name))
            self.assertIn('no speaker has checked it', d['status'])
            for f in d['features']:
                self.assertTrue(f['sources'] and set(f['sources']) <= set(d['sources']), f['id'])
            self.assertEqual(len({f['id'] for f in d['features']}), len(d['features']))
            for m in d['markers']:
                re.compile(m['pattern'])
                self.assertTrue(m['source'] and m['kind'] in ('other-place', 'caricature', 'respect', 'shared'), m['id'])
            self.assertIn('COJADS', ' '.join(d['no_go']))

    def test_local_guides_are_apart_and_labelled(self):
        for name in os.listdir(os.path.join(MTS, 'guides')):
            g = pl.load(os.path.join(MTS, 'guides', name))
            self.assertIn('聖書の訳文ではありません', g['label_ja'])
            self.assertIn('never enters the translation', g['rule'])
            self.assertTrue(all(n['sources'] for n in g['notes']))


class EveryRun(unittest.TestCase):
    """Every committed run of the pipeline: files and log agree, nothing is lost, and a withheld hand-over holds no text."""

    def runs(self):
        base = os.path.join(MTS, 'pilot', 'runs')
        return [os.path.join(base, n) for n in sorted(os.listdir(base)) if os.path.exists(os.path.join(base, n, 'log.jsonl'))]

    def test_log_and_files_agree(self):
        self.assertGreater(len(self.runs()), 3)
        for run in self.runs():
            self.assertEqual(pl.verify(run), [], run)
            refused = sum(not e['accepted'] for e in pl.read_log(run))
            kept = os.listdir(os.path.join(run, 'refused')) if os.path.isdir(os.path.join(run, 'refused')) else []
            self.assertEqual(len(kept), refused, run)

    def test_hand_overs(self):
        import run_report
        seen = 0
        for run in self.runs():
            path = os.path.join(run, 'HANDOVER.json')
            if not os.path.exists(path):
                continue
            seen += 1
            h = pl.load(path)
            judged = os.path.join(run, 'JUDGED.json')  # a person's judgement that a checker was wrong, as it went into the hand-over
            accepted = pl.load(judged) if os.path.exists(judged) else None
            self.assertEqual(h['withheld'], bool(run_report.gate(run, accepted)[0]), run)
            if accepted:
                self.assertEqual(sorted(j['id'] for j in h['checker_findings_judged_not_a_bar']), sorted(accepted), run)
            if h['withheld']:  # no verse and no piece of one: questions and reasons quote the draft
                import re
                self.assertEqual(h['verses'], [], run)
                dump = json.dumps({k: v for k, v in h.items() if k not in ('label', 'language', 'numbers')}, ensure_ascii=False)
                for v in pl.current_verses(run):
                    for clause in re.split(r'[。、]', v['text']):
                        if len(clause) > 5:
                            self.assertNotIn(clause, dump, run)
            ed = pl.output(run, 'editor')
            self.assertEqual(sorted(d['finding'] for d in ed['decisions']), sorted(f['finding'] for f in pl.finding_list(run)), run)
            if ed['edits']:  # what an editor changed was read again by somebody else
                self.assertEqual({e['ref'] for e in ed['edits']}, {e['ref'] for e in pl.output(run, 'recheck')['edits']}, run)
        self.assertEqual(seen, 10)  # John 3:16-21, John 3:14-21 seven times (Nagoya, West and East Mikawa, Osaka; Osaka, Nagoya, West Mikawa in register modern mixed), Mark 1:9-15 twice (narration test)


class NagoyaRun(unittest.TestCase):
    """The committed run: intact, honest about itself, and held back while its own checkers object."""
    RUN = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.16-21.ja-nagoya')

    def test_log_and_files_agree(self):
        self.assertEqual(pl.verify(self.RUN), [])
        self.assertEqual({e['role'] for e in pl.read_log(self.RUN)}, {'source-reader', 'drafter', 'shape-and-terms', 'back-translator', 'accuracy-checker',
                                                                     'doctrine-reader', 'dialect-checker', 'adversarial-reader', 'editor'})

    def test_every_finding_was_decided_and_disagreements_kept(self):
        ed = pl.output(self.RUN, 'editor')
        self.assertEqual(sorted(d['finding'] for d in ed['decisions']), sorted(f['finding'] for f in pl.finding_list(self.RUN)))
        self.assertTrue(all(len(d['sides']) > 1 and d['question_for_a_person'] for d in ed['disagreements']))

    def test_handover_is_withheld_without_text(self):
        h = pl.load(os.path.join(self.RUN, 'HANDOVER.json'))
        self.assertTrue(h['withheld'] and h['withheld_because'])
        self.assertEqual(h['verses'], [])
        self.assertIn('人はまだ確かめていません', h['label']['native'])
        text = json.dumps(h, ensure_ascii=False)
        for v in pl.output(self.RUN, 'drafter')['verses']:
            self.assertNotIn(v['text'], text)

    def test_a_persons_no_stops_the_hand_over(self):
        import run_report
        stops, _ = run_report.gate(self.RUN)
        judged = {s['id']: {'why': 'w', 'who': 'Ai Suzuki', 'date': '2026-12-05'} for s in stops}
        self.assertEqual(run_report.gate(self.RUN, judged)[0], [])
        text = pl.current_verses(self.RUN)[0]['text']
        for h, want in (({'fixed': None, 'rejected': [text], 'said': [], 'people_disagree': False}, 'person-rejected-Jhn.3.16'),
                        ({'fixed': None, 'rejected': [], 'said': [], 'people_disagree': True}, 'people-disagree-Jhn.3.16'),
                        ({'fixed': 'x', 'rejected': [], 'said': [], 'people_disagree': False}, 'person-wording-Jhn.3.16')):
            with mock.patch.object(pl, 'human_decisions', lambda man: {'Jhn.3.16': h}):
                self.assertEqual([s['id'] for s in run_report.gate(self.RUN, judged)[0]], [want])

    def test_the_gate_stops_for_another_place_and_for_missing_meaning(self):
        import run_report
        real = pl.output
        stops = {s['id'] for s in run_report.gate(self.RUN)[0]}
        def with_changes(run, rid):
            d = copy.deepcopy(real(run, rid))
            if rid == 'dialect-checker':
                d['forms'][0].update(status='described-for-another-place', ref='1-2')  # a reference nobody can resolve must not let it through
            if rid == 'accuracy-checker':
                d['units'][0]['status'] = 'missing'
            return d
        with mock.patch.object(pl, 'output', with_changes):
            new = [s['id'] for s in run_report.gate(self.RUN)[0] if s['id'] not in stops and 'doctrine' not in s['id']]
        self.assertEqual(sorted(i.split('-')[0] for i in new), ['accuracy', 'place'])

    def test_a_persons_decision_settles_only_its_own_point_and_only_after_a_new_reading(self):
        import run_report, shutil
        for name in ('Jhn.3.14-21.ja-nagoya', 'Jhn.3.14-21.ja-mikawa-west'):
            src = os.path.join(MTS, 'pilot', 'runs', name)
            before = {v['ref']: v['text'] for v in pl.current_verses(src, person=False)}
            now = {v['ref']: v['text'] for v in pl.current_verses(src)}
            self.assertEqual([r for r in now if now[r] != before[r]], ['Jhn.3.19'])
            self.assertEqual(now['Jhn.3.19'], before['Jhn.3.19'].replace('悪かった', '悪だった'))
            self.assertEqual(run_report.gate(src)[0], [])
            with tempfile.TemporaryDirectory() as d:
                run = os.path.join(d, name)
                shutil.copytree(src, run)
                path = pl.output_path(run, 'recheck-person')
                a = pl.load(path)
                os.remove(path)
                self.assertIn('decision-Jhn.3.19', [s['id'] for s in run_report.gate(run)[0]])  # nobody has read the change again
                a['edits'][0]['verdict'] = 'worse'
                pl.dump(a, path)
                stops = [s['id'] for s in run_report.gate(run)[0]]
                self.assertIn('decision-Jhn.3.19', stops)
                self.assertIn('accuracy-checker-12', stops)
                with self.assertRaises(ValueError):  # a second decision is a new run
                    pl.decide(run, pl.person_edits(run))
            self.assertEqual(pl.settled_disagreements(src), {'D10'})
            h = pl.load(os.path.join(src, 'HANDOVER.json'))
            self.assertEqual((len(h['questions_for_people']), [q for q in h['questions_for_people'] if q['id'] == 'D10']), (11, []))
            with open(os.path.join(src, 'SHEET.html'), encoding='utf-8') as f:
                self.assertNotIn('悪かった', f.read())
            self.assertIn('not checked by people', h['status'])
            self.assertIn('one wording was chosen', h['human_review'])
            self.assertTrue(all('not checked by people' in v['status'] for v in h['verses']))

    def test_a_decision_that_changes_more_than_it_says_is_refused(self):
        import shutil
        with tempfile.TemporaryDirectory() as d:
            run = os.path.join(d, 'r')
            shutil.copytree(self.RUN, run)
            v = copy.deepcopy(pl.current_verses(run)[3])
            data = {'said_by': 'reader 7', 'date': '2026-12-05', 'how': 'h', 'decision': 'd', 'revised_verses': [dict(v, text=v['text'].replace('悪かった', '悪だった') + 'また。')],
                    'edits': [{'ref': v['ref'], 'before': '悪かった', 'after': '悪だった', 'because_of': ['doctrine-reader-999']}]}
            problems = ' '.join(pl.decide(run, data))
            self.assertIn('only this change', problems)
            self.assertIn('unknown findings', problems)
            self.assertTrue(pl.decide(run, dict(data, said_by='Claude')))
            self.assertIsNone(pl.person_edits(run))

    def test_nobody_can_judge_a_persons_no_away(self):
        import run_report
        ok = {'why': 'w', 'who': 'Ai Suzuki', 'date': '2026-12-05'}
        for i in ('person-rejected-Jhn.3.16', 'people-disagree-Jhn.3.16', 'planted'):
            with self.assertRaises(ValueError):
                run_report.gate(self.RUN, {i: ok})

    def test_a_verse_in_two_drafts_can_be_answered_in_both(self):
        import csv, review
        for passage in ('Jhn.3.16-21', 'Jhn.3.14-21'):
            with tempfile.TemporaryDirectory() as d:
                sheet = review.write_sheet(passage, 'ja-nagoya', os.path.join(d, 's.csv'))
                with open(sheet, encoding='utf-8-sig', newline='') as f:
                    rows = list(csv.DictReader(f))
                for r in rows:
                    r.update(judged='sound', decision='accept', date='2026-12-05', reviewer_name='reader 7')
                with open(sheet, 'w', encoding='utf-8-sig', newline='') as f:
                    w = csv.DictWriter(f, fieldnames=review.COLUMNS)
                    w.writeheader()
                    w.writerows(rows)
                added, refused = review.import_sheet(sheet, os.path.join(d, 'x.jsonl'))
                self.assertEqual((len(added), refused), (len(rows), []), passage)

    def test_the_sheet_asks_first_what_holds_the_draft_back_and_what_nobody_confirmed(self):
        import family_pages, run_report
        run = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.14-21.ja-mikawa-west')
        self.assertEqual(run_report.first_questions(self.RUN), ('D1', 'D10', 'D8'))
        self.assertIn('data-k="D10"', family_pages.marking_sheet(self.RUN, family_pages.questions_of(self.RUN), ('D10',)).split('<details>')[0])
        page = family_pages.marking_sheet(run, family_pages.questions_of(run))
        head = page.split('<details>')[0]
        for want in ('data-k="W1"', 'data-k="W2"', 'data-k="W4"'):
            self.assertIn(want, head)
        self.assertIn('例：西三河1', page)
        with self.assertRaises(ValueError):
            family_pages.marking_sheet(self.RUN + '.planted', [])

    def test_the_sentence_page_reads_back_without_its_title(self):
        import family_pages
        got = family_pages.read_sentences('s01 :  / 雨が降っとる\n呼び名と日付: 名古屋1\u30002026-12-06')
        self.assertEqual((got['answers'], got['code'], got['date'], got['not_read']), ({'s01': {'answer': '雨が降っとる'}}, '名古屋1', '2026-12-06', []))

    def test_a_run_with_planted_errors_gives_out_nothing(self):
        import run_report
        planted = self.RUN + '.planted'
        self.assertEqual(pl.verify(planted), [])
        self.assertIn('TEST ONLY', pl.load(os.path.join(planted, 'run.json'))['label'])
        with self.assertRaises(SystemExit):
            run_report.main([planted])
        self.assertFalse([n for n in os.listdir(planted) if n.startswith(('REPORT', 'SHEET', 'HANDOVER', 'DRAFT'))])

    def test_verify_sees_a_changed_script_result_and_an_output_without_a_log_line(self):
        import shutil
        with tempfile.TemporaryDirectory() as d:
            run = os.path.join(d, 'r')
            shutil.copytree(self.RUN, run)
            path = os.path.join(run, 'outputs', '03-shape-and-terms-after-editor.json')
            pl.dump(dict(pl.load(path), findings=[]), path)
            pl.dump({}, os.path.join(run, 'outputs', '99-x.json'))
            self.assertEqual(len(pl.verify(run)), 2)

    def test_the_gate_opens_only_for_a_person_with_a_reason_and_a_date(self):
        import run_report
        stops, _ = run_report.gate(self.RUN)
        for bad in ('because', {'why': 'w', 'date': '2026-12-05'}, {'why': 'w', 'who': 'Claude', 'date': '2026-12-05'}, {'why': 'w', 'who': 'Ai Suzuki'}):
            with self.assertRaises(ValueError):
                run_report.gate(self.RUN, {stops[0]['id']: bad})
        left, judged = run_report.gate(self.RUN, {stops[0]['id']: {'why': 'w', 'who': 'Ai Suzuki', 'date': '2026-12-05'}})
        self.assertEqual((len(left), judged[0]['judged']['who']), (len(stops) - 1, 'Ai Suzuki'))

    def test_usfm_keeps_text_added_words_and_notes_and_says_what_it_is(self):
        import usfm
        with open(os.path.join(self.RUN, 'DRAFT.usfm'), encoding='utf-8') as f:
            text = f.read()
        self.assertTrue(text.startswith('\\id JHN '))
        self.assertIn('\\rem DRAFT, NOT SCRIPTURE', text)
        self.assertIn(usfm.LABEL_FOOTNOTE, text)
        verses = pl.current_verses(self.RUN)
        self.assertEqual(usfm.from_usfm(text), [{k: v[k] for k in ('ref', 'text', 'notes')} for v in verses])
        v = {'ref': 'Jhn.3.16', 'text': 'そ［の］子', 'notes': ['注']}
        got = usfm.to_usfm('Jhn.3.16', 'x', [v])
        self.assertIn('\\v 16 そ\\add の\\add*子', got)
        self.assertEqual(usfm.from_usfm(got), [v])

    def test_the_review_sheet_shows_the_greek_the_draft_was_made_from(self):
        import review
        rows = review.sheet_rows(PASSAGE, 'ja-nagoya')
        self.assertEqual({r['base_text'] for r in rows}, {'Byzantine (Robinson-Pierpont 2005)'})
        self.assertIn('υἱὸν αὐτοῦ τὸν μονογενῆ', rows[0]['greek_base'])
        self.assertEqual({r['base_text'] for r in review.sheet_rows('Luk.1.1-4', 'ja-seeker')}, {'NA28'})

    def test_agents_opened_only_their_own_prompt(self):
        audit = pl.load(os.path.join(self.RUN, 'audit.json'))['roles']
        own = {r['id']: ['%02d-%s.txt' % (r['order'], r['id'])] for r in pl.roles()}
        own.update({'back-translator': ['task-a.txt'], 'adversarial-reader': ['task-b.txt']})  # the blind roles got their prompt under a name that says nothing
        self.assertEqual({r: a['opened'] for r, a in audit.items()}, {r: own[r] for r in audit})
        self.assertFalse([n for a in audit.values() for n in a['shell_named'] if 'stage_b' in n or 'jsonl' in n])

    def test_planted_errors_the_script_finds_and_misses(self):
        import planted_errors
        rows = planted_errors.run(self.RUN)
        self.assertEqual([what for what, _, found in rows if found is None], [])
        self.assertEqual([what for what, _, found in rows if not found],
                         ['light and darkness change places', 'a whole sentence is added without brackets', '"whoever" becomes "some of those who"',
                          'a small word is dropped: "already"', 'a local word is added without brackets', 'who does it is turned round'])

    def test_pages_for_the_family_name_nobody_and_send_nothing(self):
        for name in ('SHEET.html', 'SENTENCES.html'):
            with open(os.path.join(self.RUN, name), encoding='utf-8') as f:
                page = f.read()
            self.assertNotRegex(page, r'fetch\(|XMLHttpRequest|<form|https?://')
        with open(os.path.join(self.RUN, 'SHEET.html'), encoding='utf-8') as f:
            self.assertIn('人はまだ確かめていません', f.read())

    def test_roles_that_write_text_get_no_share_alike_notes(self):
        by = {r['id']: r for r in pl.roles()}
        run = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.16-21.ja-nagoya')  # a profile with a dialect file, and a run whose editor prompt can be built
        notes = [n['note'] for v in SB['verses'] for n in v['stage_b']['context_notes'] if 'unfoldingWord' in n['source']]
        notes += [t['definition'] for t in CTX['key_terms']] + [s['note'] for s in CTX['setting']]
        for rid in ('source-reader', 'drafter', 'editor'):
            self.assertFalse({'stage_b', 'context', 'sourced_notes'} & set(by[rid]['sees']), rid)
            prompt = pl.build_prompt(run, rid)
            self.assertFalse([n for n in notes if n[:60] in prompt], rid)


@unittest.skipUnless(os.path.exists(os.path.join(ROOT, 'data', 'bench-texts', 'jpnm.jsonl')), 'needs the public domain Freedom Bible text (importers)')
class Commentary(unittest.TestCase):
    """The other product: notes beside an existing open Bible."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run = os.path.join(self.tmp.name, 'c')
        self.man = pl.new_run(self.run, PASSAGE, 'ja-nagoya', open_text='jpnm', product='commentary')
        std = pl.open_standard_text(self.man)['verses']
        sid = pl.sourced_notes(SB, CTX)[0]['source_id']
        self.answer = {'passage': PASSAGE, 'standard_text': 'jpnm', 'verses': [
            {'ref': r, 'notes': [{'id': r + '.n1', 'about': t[:4], 'kind': 'word', 'says': '説明', 'sources': [sid]}]} for r, t in std.items()]}

    def tearDown(self):
        self.tmp.cleanup()

    def give(self, rid, data):
        if not os.path.exists(pl.prompt_path(self.run, rid)):
            pl.prepare(self.run, rid)
        return pl.record(self.run, rid, json.dumps(data, ensure_ascii=False), 'test-model', when=WHEN)

    def test_needs_an_open_bible(self):
        for kw in ({}, {'open_text': 'kougo'}):
            with self.assertRaises(ValueError):
                pl.open_standard_text(pl.new_run(os.path.join(self.tmp.name, 'x%d' % len(kw)), PASSAGE, 'ja-nagoya', product='commentary', **kw))

    def test_script_refuses_what_has_no_ground(self):
        cases = {'is not in the Bible text': {'about': 'ないことば'}, 'no source': {'sources': []}, 'no source \'tn': {'sources': ['tn JHN 9:9 zzzz']},
                 'longer than 120': {'says': 'あ' * 121}, 'only a local note does': {'sources': ['g1']}}
        for why, change in cases.items():
            bad = copy.deepcopy(self.answer)
            bad['verses'][0]['notes'][0].update(change)
            self.assertTrue(any(why in p for p in self.give('commentator', bad)), why)

    def test_only_supported_notes_leave_the_run_and_the_text_is_unchanged(self):
        self.assertEqual(self.give('commentator', self.answer), [])
        ids = [v['notes'][0]['id'] for v in self.answer['verses']]
        st = {'notes': [{'id': i, 'status': 'supported' if n else 'wrong', 'why': 'w'} for n, i in enumerate(ids)], 'missing': []}
        self.assertIn('exactly one status', self.give('commentary-checker', dict(st, notes=st['notes'][1:]))[0])
        self.assertEqual(self.give('commentary-checker', st), [])
        import run_report
        d = run_report.commentary(self.run)
        self.assertEqual([len(v['notes']) for v in d['verses']], [0] + [1] * (len(ids) - 1))
        self.assertEqual([n['id'] for n in d['left_out']], ids[:1])
        self.assertEqual({v['ref']: v['standard_text'] for v in d['verses']}, pl.open_standard_text(self.man)['verses'])
        self.assertIn('人はまだ確かめていません', d['label']['native'])


if __name__ == '__main__':
    unittest.main()
