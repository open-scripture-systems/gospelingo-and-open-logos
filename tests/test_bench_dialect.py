"""BB 0.3: home-language texts. Passage checks, speakers' ratings, mixing pointers; no naturalness number and no total."""
import json, os, re, tempfile, unittest

from bench.text import run as bbrun
from bench.text.engine import dialect, passage_checks, review, textio

REF = dialect.load_dialect('ja-nagoya')
W = {r: '%08x' % i for i, r in enumerate(('Jhn.3.16', 'Jhn.3.17', 'Jhn.3.18'))}  # short hashes, as the sheet writes them
SHEET = ('名古屋の言葉で読む\nJhn.3.16#%s : 言う / いいと思う\nJhn.3.16#%s 録音 : 録音 1\nJhn.3.17#%s : 言わない\nJhn.3.18#%s :  / うちでは違う\n'
         'D1 :  / 神さまの子だと思った\n呼び名と日付: 名古屋1 2026-12-05' % (W['Jhn.3.16'], W['Jhn.3.16'], W['Jhn.3.17'], W['Jhn.3.18']))


def text(**kw):
    return {k.replace('_', '.'): {'ref': k, 'text': v} for k, v in kw.items()}


class Mixing(unittest.TestCase):
    def kinds(self, t):
        return [(p['marker'], p['form']) for p in dialect.mixing(text(Jhn_3_16=t), REF)['pointers']]

    def test_other_places_are_pointed_at(self):
        self.assertEqual(self.kinds('神さまがくれたさかいに。'), [('K2', 'さかい')])
        self.assertEqual([k for k, _ in self.kinds('ほんまに信じてしもた。')], ['K4', 'K7'])
        self.assertEqual(self.kinds('光が来ただら。'), [('M2', 'だら')])
        self.assertEqual([k for k, _ in self.kinds('光が来たんだがや。')], ['C1'])
        self.assertEqual([k for k, _ in self.kinds('神さまが愛してみえる。')], ['R1'])

    def test_shared_and_ordinary_words_are_not(self):
        for t in ('悪いことをしとる人は、光のとこに来ん。', '信じとらんもんで、もうさばかれとる。', '滅びんように、永遠のいのちをもらう。',
                  '死んだら終わりだと思っとった。', 'はやく来やあ。', '神さまがおる。', '光を好かんで、来おへん。', '変な話だけど、ほんとだで。',
                  '見えるようになる。', '子や孫に話した。'):
            self.assertEqual(self.kinds(t), [], t)

    def test_no_share_and_no_score(self):
        d = dialect.mixing(text(Jhn_3_16='さかいに'), REF)
        self.assertFalse([k for k in d if re.search('share|score|total|rate', k)])


class Naturalness(unittest.TestCase):
    refs = {r: {'ref': r, 'text': 'x' + r} for r in ('Jhn.3.16', 'Jhn.3.17', 'Jhn.3.18')}

    def test_unrated_until_a_speaker_answers(self):
        with tempfile.TemporaryDirectory() as d:
            n = dialect.naturalness('x', self.refs, d)
            self.assertEqual((n['status'], n['speakers'], n['verses_answered']), ('unrated', 0, 0))
            self.assertEqual(dialect.record('x', SHEET, self.refs, W, d)[1], [])
            self.assertEqual(dialect.record('x', SHEET, self.refs, W, d)[1], [])  # the same sheet twice counts once
            dialect.record('x', SHEET.replace('名古屋1', '名古屋2').replace('言う /', '言わない /'), self.refs, W, d)
            n = dialect.naturalness('x', self.refs, d)
            self.assertEqual((n['status'], n['speakers'], n['verses_answered']), ('partial', 2, 2))
            self.assertEqual(n['answers'], {'would-say': 1, 'would-say-but-odd': 0, 'would-not-say': 3, 'makes-me-laugh': 0})
            self.assertEqual(n['speakers_disagree'], ['Jhn.3.16'])
            self.assertFalse([k for k in n if re.search('share|score|mean|average|percent', k)])
            newer = dict(self.refs, **{'Jhn.3.17': {'ref': 'Jhn.3.17', 'text': 'another wording'}})
            n = dialect.naturalness('x', newer, d)
            self.assertEqual((n['verses_answered'], n['answers_about_an_older_wording']), (1, 2))

    def test_nothing_a_speaker_wrote_is_dropped(self):
        with tempfile.TemporaryDirectory() as d:
            dialect.record('x', SHEET, self.refs, W, d)
            with open(os.path.join(d, 'x.json'), encoding='utf8') as f:
                got = json.load(f)
        self.assertEqual([(r['ref'], r['answer'], r['comment']) for r in got['ratings']][2], ('Jhn.3.18', 'no mark', 'うちでは違う'))
        self.assertEqual(got['other_answers'], [{'about': 'Jhn.3.16', 'recording': '録音 1', 'rater': '名古屋1', 'date': '2026-12-05'},
                                                {'about': 'D1', 'answer': '神さまの子だと思った', 'rater': '名古屋1', 'date': '2026-12-05'}])

    def test_pasted_without_its_title_the_first_answer_still_counts(self):
        new, other, problems = dialect.parse_answers(SHEET.split('\n', 1)[1], W)
        self.assertEqual((problems, new[0]['ref'], new[0]['answer']), ([], 'Jhn.3.16', 'would-say'))

    def test_the_sheet_needs_a_code_a_date_known_marks_and_the_wording_that_stands(self):
        for bad, why in ((SHEET.replace('名古屋1', ''), 'no speaker'), (SHEET.replace('名古屋1', 'Claude Opus'), 'no speaker'),
                         (SHEET.replace('2026-12-05', ''), 'no date'), (SHEET.replace('言わない', '最高'), 'is not one of'),
                         (SHEET.replace(W['Jhn.3.17'], 'deadbeef'), 'another wording'), (SHEET + '\nなにかの行', 'not understood')):
            with tempfile.TemporaryDirectory() as d:
                problems = dialect.record('x', bad, self.refs, W, d)[1]
                self.assertTrue(any(why in p for p in problems), (why, problems))
                self.assertEqual(os.listdir(d), [])

    def test_the_page_and_the_importer_speak_the_same_language(self):
        """The committed sheet carries the hashes the importer expects for the draft that stands."""
        meta = textio.load_target('mts-nagoya-jhn3')
        want = dialect.wordings_of(os.path.join(textio.ROOT, meta['draft']))
        with open(os.path.join(textio.ROOT, 'mts', 'pilot', 'runs', 'Jhn.3.16-21.ja-nagoya', 'SHEET.html'), encoding='utf8') as f:
            page = f.read()
        for ref, h in want.items():
            self.assertIn('data-k="%s#%s"' % (ref, h), page)
        for mark in dialect.ANSWERS:
            self.assertIn('value="%s"' % mark, page)
        self.assertIn('呼び名と日付: ', page)

    def test_no_rating_is_committed_without_a_speaker(self):
        if os.path.isdir(dialect.RATINGS):
            for f in os.listdir(dialect.RATINGS):
                with open(os.path.join(dialect.RATINGS, f), encoding='utf8') as h:
                    for r in json.load(h)['ratings']:
                        self.assertNotRegex(r['rater'], r'(?i)claude|gpt|model|test')


class PassageChecks(unittest.TestCase):
    def test_file(self):
        d = passage_checks.load('Jhn.3.16-21')
        self.assertIn('no item has been reviewed by a person yet', d['status'])
        ids = [i['id'] for i in d['items']]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual({i['kind'] for i in d['items']}, {'unit', 'repetition', 'image', 'listener'})
        self.assertTrue(all(i['source'] and i['keep'] and re.match(r'Jhn\.3\.(1[6-9]|2[01])$', i['ref']) for i in d['items']))

    def test_review_sheet_puts_two_texts_side_by_side_and_imports(self):
        metas = [textio.load_target('jpnm'), dict(textio.load_target('jpnm'), id='other')]
        texts = {m['id']: text(Jhn_3_16='x') for m in metas}
        rows = review.build_rows(metas, texts, ('Jhn.3.16-21',))
        self.assertEqual([r['target'] for r in rows[:2]], ['jpnm', 'other'])
        with tempfile.TemporaryDirectory() as d:
            p = review.write_sheet(rows, os.path.join(d, 's.csv'), True)
            with open(p, encoding='utf8') as f:
                lines = f.read()
            self.assertIn('AI draft: no person has reviewed this check yet', lines)
            first = rows[0]
            with open(p, 'w', encoding='utf8') as f:
                f.write('item,ref,target,answer,note,reviewer,date\n%s,%s,jpnm,yes,,YT,2026-12-05\n' % (first['item'], first['ref']))
            self.assertEqual(review.import_sheet(p, d), (1, []))


class Result(unittest.TestCase):
    def test_only_dialect_targets_get_the_block_and_it_has_no_total(self):
        folder = textio.RESULTS
        for f in sorted(os.listdir(folder)):
            if not f.endswith('.json') or f == 'summary.json':
                continue
            with open(os.path.join(folder, f), encoding='utf8') as h:
                r = json.load(h)
            meta = textio.load_target(r['id'])
            self.assertEqual('dialect' in r['dimensions']['target_context'], 'dialect' in meta, f)
            if 'dialect' in meta:
                d = r['dimensions']['target_context']['dialect']
                self.assertEqual(set(d), {'mixing', 'naturalness', 'meaning_agreement'})
                self.assertEqual(d['meaning_agreement']['answered_for_both_by_the_same_person'], {q: 0 for q in meta['passage_checks']})
                self.assertIn('human only', d['naturalness']['method'])
                self.assertNotIn('score', json.dumps(list(d['naturalness'])))

    def test_table_for_dialect_texts_is_empty_without_one(self):
        self.assertEqual(bbrun.dialect_lines([{'dimensions': {'target_context': {}}}]), [])


if __name__ == '__main__':
    unittest.main()
