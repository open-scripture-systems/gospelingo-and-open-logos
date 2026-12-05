"""Biblical Benchmark engine: unit tests on small synthetic fixtures (no downloaded data needed)."""
import glob
import json
import os
import shutil
import tempfile
import unittest

from bench.text import run
from bench.text.engine import faithfulness, importers, readability, refs, review, textio

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Refs(unittest.TestCase):
    def test_codes(self):
        self.assertEqual(len(refs.BOOKS), 66)
        self.assertEqual(refs.norm('John.1.1'), 'Jhn.1.1')
        self.assertEqual(refs.norm('Jhn.1.1'), 'Jhn.1.1')
        self.assertEqual(refs.norm('JHN 3:16'), 'Jhn.3.16')
        self.assertEqual(refs.norm('Ps.23.1'), 'Psa.23.1')
        self.assertEqual(refs.norm('Matt.5.3'), 'Mat.5.3')
        self.assertIsNone(refs.book_code('Tob'))
        self.assertEqual(refs.testament('Gen.1.1'), 'OT')
        self.assertEqual(refs.expand('Rom.3.23-26'), ['Rom.3.23', 'Rom.3.24', 'Rom.3.25', 'Rom.3.26'])
        with self.assertRaises(ValueError):
            refs.norm('Xyz.1.1')


class ReadabilityEnglish(unittest.TestCase):
    def test_syllables(self):
        for w, n in (('the', 1), ('beginning', 3), ('people', 2), ('loved', 1), ('wanted', 2), ('everlasting', 4)):
            self.assertEqual(readability.syllables(w), n, w)

    def test_scores(self):
        s = readability.english([['The cat sat. The dog ran.', 'Thou hast seen it.']])
        self.assertEqual(s['sentences'], 3)
        self.assertEqual(s['words'], 10)
        self.assertAlmostEqual(s['words_per_sentence'], 3.33, places=2)
        self.assertGreater(s['archaic_form_share'], 0)

    def test_sentences_cross_verse_breaks(self):
        s = readability.english([['In the beginning God created', 'the heavens and the earth.']])
        self.assertEqual(s['sentences'], 1)

    def test_proper_nouns_not_rare(self):
        s = readability.english([['Then Zerubbabel went to Babylon.']])
        self.assertEqual(s['rare_word_share'], 0.0)

    def test_ngsl_loaded(self):
        f = readability.ngsl_forms()
        self.assertGreater(len(f), 10000)
        self.assertIn('beginning', f)


class ReadabilityJapanese(unittest.TestCase):
    def test_joyo_list(self):
        j = readability.joyo()
        self.assertEqual(len([c for c in j]), 2140)  # 2136 plus 4 common variant forms
        self.assertIn('神', j)
        self.assertNotIn('萬', j)

    def test_scores(self):
        s = readability.japanese([['初めに言があった。', '言は神と共にあった。']])
        self.assertEqual(s['sentences'], 2)
        self.assertEqual(s['non_joyo_kanji_share'], 0.0)
        self.assertGreater(s['kanji_ratio'], 0)
        old = readability.japanese([['萬の物これに由りて成り、言は神なりき。']])
        self.assertGreater(old['non_joyo_kanji_share'], 0)
        self.assertGreater(old['classical_markers_per_100_sentences'], 0)

    def test_dispatch(self):
        self.assertIsNone(readability.score('de', [['Im Anfang war das Wort.']]))
        self.assertIsNotNone(readability.score('ja-JP', [['神。']]))


class Importers(unittest.TestCase):
    def test_usfm_alignment_markup_and_bridges(self):
        usfm = ('\\id MAT\n\\c 7\n\\v 12 \\zaln-s |x-strong="G1"\\*\\w So|x-occurrence="1"\\w*\\zaln-e\\* '
                '{then}.\\f + \\fr 7:12 \\ft note\\f*\n\\v 13-14 Two verses.\n\\s1 Heading\n\\v 15 Next.')
        out = importers.usfm_verses(usfm, 'Mat')
        self.assertEqual(out[0], {'ref': 'Mat.7.12', 'text': 'So then.', 'added': [[3, 7]]})
        self.assertEqual(out[2], {'ref': 'Mat.7.14', 'text': '', 'merged_into': 'Mat.7.13'})
        self.assertEqual(out[3]['text'], 'Next.')

    def test_osis_milestones_added_and_japanese(self):
        x = ('<verse osisID="Matt.1.6" sID="a" />And Solomon of her <transChange type="added">that had been the'
             '</transChange> wife;<verse eID="a" /><verse osisID="Tob.1.1" sID="b" />x<verse eID="b" />')
        out = importers.osis_verses(x)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]['text'], 'And Solomon of her that had been the wife;')
        s, e = out[0]['added'][0]
        self.assertEqual(out[0]['text'][s:e], 'that had been the')
        ja = importers.osis_verses('<verse osisID="John.1.1 John.1.2"><w gloss="はじ">初</w>めに 言</verse>', ja=True)
        self.assertEqual(ja[0]['text'], '初めに言')
        self.assertEqual(ja[1]['merged_into'], 'Jhn.1.1')


class Faithfulness(unittest.TestCase):
    def text(self, rows):
        return {r['ref']: dict(r) for r in rows}

    def test_coverage_counts_known_text_critical_apart(self):
        rows = [{'ref': 'Phm.1.%d' % i, 'text': 'x'} for i in range(1, 26)]
        rows.pop(4)  # Phm 1:5 missing
        acts = textio.load_json('versification-kjv.json')['books']['Act']
        rows += [{'ref': 'Act.%d.%d' % (c, v), 'text': 'y'} for c, n in enumerate(acts, 1) for v in range(1, n + 1)
                 if (c, v) != (8, 37)]
        c = faithfulness.verse_coverage(self.text(rows))
        self.assertEqual(c['missing_refs'], ['Phm.1.5'])
        self.assertEqual(c['missing_known_text_critical'], ['Act.8.37'])
        self.assertNotIn('Act.8.37', c['missing_refs'])

    def test_merged_and_omitted_not_missing(self):
        rows = [{'ref': 'Jud.1.%d' % i, 'text': 'x'} for i in range(1, 26)]
        rows[1] = {'ref': 'Jud.1.2', 'text': '', 'merged_into': 'Jud.1.1'}
        rows[2] = {'ref': 'Jud.1.3', 'text': '', 'omitted': True}
        c = faithfulness.verse_coverage(self.text(rows))
        self.assertEqual(c['missing_count'], 0)
        self.assertEqual(c['omitted_refs'], ['Jud.1.3'])
        self.assertEqual(c['NT']['share'], round(24 / 25, 4))

    def test_marked_additions(self):
        self.assertEqual(faithfulness.marked_additions(self.text([{'ref': 'Jud.1.1', 'text': 'abcd'}]))['status'],
                         'not marked')
        m = faithfulness.marked_additions(self.text([{'ref': 'Jud.1.1', 'text': 'abcd', 'added': [[0, 1]]}]))
        self.assertEqual(m['share'], 0.25)

    def test_alignment_without_db_is_not_zero(self):
        a = faithfulness.alignment_coverage('BSB', '/nonexistent.sqlite')
        self.assertIsNone(a['share'])
        self.assertEqual(a['status'], 'not measured')


class GroundTruth(unittest.TestCase):
    def test_sets_are_well_formed(self):
        for name in ('creeds.json', 'cross.json', 'context-markers.json'):
            gt = textio.load_json(name)
            self.assertIn('version', gt)
            self.assertTrue(gt.get('source') or gt.get('verse_source'), name)
            ids = [i['id'] for i in gt['items']]
            self.assertEqual(len(ids), len(set(ids)), name)
            for i in gt['items']:
                refs.parse(i['ref'])
        creeds = textio.load_json('creeds.json')
        arts = {a['id'] for a in creeds['articles']}
        used = {a for i in creeds['items'] for a in i['articles']}
        self.assertTrue(used <= arts)
        missing = {a['id'] for a in creeds['articles'] if 'no_check' not in a} - used
        self.assertEqual(missing, set(), 'every creed article has at least one check')
        for ref in ('Jhn.1.1', 'Jhn.1.14', 'Jhn.20.28', 'Php.2.6', 'Col.2.9', 'Tit.2.13', 'Heb.1.8', '1Co.15.3',
                    'Mat.28.19'):
            self.assertIn(ref, {i['ref'] for i in creeds['items']})
        cross = textio.load_json('cross.json')
        self.assertEqual({i['theme'] for i in cross['items']}, set(cross['themes']))

    def test_sample_size_and_genres(self):
        _, ps = run.sample_passages()
        n = sum(len(p['refs']) for p in ps)
        self.assertTrue(180 <= n <= 240, n)
        self.assertEqual({p['testament'] for p in ps}, {'OT', 'NT'})
        self.assertGreaterEqual(len({p['genre'] for p in ps}), 7)

    def test_versification(self):
        v = textio.load_json('versification-kjv.json')['books']
        self.assertEqual(len(v), 66)
        self.assertEqual(sum(sum(x) for x in v.values()), 31102)

    def test_targets_valid(self):
        for p in glob.glob(os.path.join(textio.TARGETS, '*.json')):
            tid = os.path.basename(p)[:-5]
            meta = textio.load_target(tid)
            self.assertIn(meta['language'], ('en', 'ja'))


class EndToEnd(unittest.TestCase):
    """Run the whole pipeline on a two-target fixture in a temporary folder."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.texts = os.path.join(self.tmp, 'texts')
        self.results = os.path.join(self.tmp, 'results')
        self.targets = os.path.join(self.tmp, 'targets')
        os.makedirs(self.targets)
        self.secret = 'Zzyzx secret wording that must never be published'
        en = [{'ref': 'Jhn.1.%d' % i, 'text': '%s number %d.' % (self.secret, i)} for i in range(1, 15)]
        en.append({'ref': 'Jhn.20.28', 'text': 'Thomas answered him, Quuxlord and my God.'})
        ja = [{'ref': 'Jhn.1.%d' % i, 'text': '初めに言があった。秘密の言葉%d。' % i} for i in range(1, 15)]
        textio.write_text(os.path.join(self.texts, 'fx-en.jsonl'), en)
        textio.write_text(os.path.join(self.texts, 'fx-ja.jsonl'), ja)
        for tid, lang in (('fx-en', 'en'), ('fx-ja', 'ja')):
            with open(os.path.join(self.targets, tid + '.json'), 'w') as f:
                json.dump({'id': tid, 'name': tid, 'language': lang, 'year': 2026, 'publisher': 'test',
                           'licence': 'All rights reserved', 'can_publish_text': False}, f)
        self._targets = textio.TARGETS
        textio.TARGETS = self.targets

    def tearDown(self):
        textio.TARGETS = self._targets
        shutil.rmtree(self.tmp)

    def test_run_and_no_text_in_results(self):
        rc = run.main(['fx-en', 'fx-ja', '--texts', self.texts, '--results', self.results, '--db', '/none'])
        self.assertEqual(rc, 0)
        with open(os.path.join(self.results, 'fx-en.json')) as f:
            r = json.load(f)
        self.assertEqual(set(r['dimensions']), set(run.DIMENSIONS))
        self.assertEqual(r['dimensions']['possible_heresy']['creeds']['status'], 'unrated')
        self.assertIsNone(r['dimensions']['faithfulness']['alignment_coverage']['share'])
        self.assertEqual(r['dimensions']['readability']['sample_coverage']['verses_present'], 14)
        with open(os.path.join(self.results, 'summary.json')) as f:
            s = json.load(f)
        self.assertEqual([t['id'] for t in s['targets']], ['fx-en', 'fx-ja'])
        for p in glob.glob(os.path.join(self.results, '*')):
            with open(p, encoding='utf8') as f:
                body = f.read()
            self.assertNotIn('Zzyzx', body, p)
            self.assertNotIn('秘密', body, p)
            self.assertNotIn('Quuxlord', body, p)

    def test_review_sheet_hides_unpublishable_text(self):
        metas = [textio.load_target('fx-en')]
        texts = {'fx-en': textio.load_text(os.path.join(self.texts, 'fx-en.jsonl'))}
        rows = review.build_rows(metas, texts, ('creeds',))
        jn = [r for r in rows if r['item'] == 'cr-jhn-20-28'][0]
        self.assertEqual(jn['keyword_hint'], 'yes')
        out = review.write_sheet(rows, os.path.join(self.tmp, 'sheet.csv'), private=False)
        with open(out, encoding='utf8') as f:
            body = f.read()
        self.assertNotIn('Quuxlord', body)
        self.assertIn('text not published', body)
        out = review.write_sheet(rows, os.path.join(self.tmp, 'private.csv'), private=True)
        with open(out, encoding='utf8') as f:
            self.assertIn('Quuxlord', f.read())

    def test_human_answers_are_summarised(self):
        reviews = os.path.join(self.tmp, 'reviews')
        os.makedirs(reviews)
        with open(os.path.join(reviews, 'fx-en.json'), 'w') as f:
            json.dump({'target': 'fx-en', 'reviews': [
                {'item': 'cr-jhn-1-1', 'answer': 'yes', 'reviewer': 'a'},
                {'item': 'cr-jhn-1-1', 'answer': 'no', 'reviewer': 'b'},
                {'item': 'cr-jhn-20-28', 'answer': 'no', 'reviewer': 'a'},
                {'item': 'cr-jhn-20-28', 'answer': 'yes', 'reviewer': 'a'}]}, f)
        old = textio.REVIEWS
        textio.REVIEWS = reviews
        try:
            h = run.human_reviews('fx-en', 'creeds')
        finally:
            textio.REVIEWS = old
        self.assertEqual(h['status'], 'partial')
        self.assertEqual(h['answered'], 2)
        self.assertEqual(h['reviewers_disagree'], ['cr-jhn-1-1'])
        self.assertEqual(h['items_answered_no'], ['cr-jhn-1-1'])  # cr-jhn-20-28: reviewer a changed no to yes
        self.assertEqual(h['answers'], {'yes': 1, 'no': 0, 'ambiguous': 0, 'na': 0})


class PublishedResults(unittest.TestCase):
    """The committed results must hold no verse text of any input (skipped when the texts are not on this machine)."""

    def test_no_input_text_in_committed_results(self):
        files = [p for ext in ('*.json', '*.md') for p in glob.glob(os.path.join(textio.RESULTS, '**', ext), recursive=True)]
        texts = glob.glob(os.path.join(textio.TEXTS, '*.jsonl'))
        if not files or not texts:
            self.skipTest('no results or no bench texts on this machine')
        body = ''
        for p in files:
            with open(p, encoding='utf8') as f:
                body += f.read()
        checked = 0
        for p in texts:
            with open(p, encoding='utf8') as f:
                for n, line in enumerate(f):
                    if n % 97:
                        continue
                    t = json.loads(line).get('text', '')
                    piece = t[:40]
                    if len(piece) >= 25:
                        checked += 1
                        self.assertNotIn(piece, body, '%s: %s' % (os.path.basename(p), json.loads(line)['ref']))
        self.assertGreater(checked, 0)

    def test_gitignore_keeps_texts_out(self):
        with open(os.path.join(ROOT, '.gitignore')) as f:
            self.assertIn('data/bench-texts/', f.read())


if __name__ == '__main__':
    unittest.main()
