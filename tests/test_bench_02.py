"""BB-Text 0.2: Japanese run features, Greek-side pointers, the review import and the draft-numbers section.
Small synthetic fixtures only; nothing here needs downloaded data."""
import csv
import json
import os
import shutil
import sqlite3
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

from bench.text.engine import faithfulness, readability, refs, review, textio  # noqa: E402
import bench_section  # noqa: E402


class RunFeatures(unittest.TestCase):
    def test_runs_are_maximal_strings_of_one_script(self):
        # kanji runs 初 言 言 神 (length 1 each); one sentence, one tooten
        f = readability.script_runs([['初めに言があった、言は神であった。']])
        self.assertEqual(f['mean_kanji_run'], 1.0)
        self.assertEqual(f['tooten_per_sentence'], 1.0)
        self.assertEqual(f['letters_per_sentence'], 15.0)

    def test_katakana_with_long_mark_is_one_run_and_latin_is_apart(self):
        f = readability.script_runs([['エルサレムの町。ABC。']])
        self.assertEqual(f['mean_katakana_run'], 5.0)
        self.assertIsNotNone(f['tateisi_rs_relative'])

    def test_longer_kanji_runs_lower_the_relative_score(self):
        easy = readability.script_runs([['わたしはかみをしんじます。']])
        hard = readability.script_runs([['我汝等救世主信仰告白実践。']])
        self.assertGreater(easy['tateisi_rs_relative'], hard['tateisi_rs_relative'])

    def test_japanese_scorer_carries_the_features_and_keeps_old_keys(self):
        s = readability.japanese([['初めに言があった。']])
        for k in ('kanji_ratio', 'chars_per_sentence', 'non_joyo_kanji_share', 'run_features'):
            self.assertIn(k, s)

    def test_no_japanese_text_gives_none(self):
        self.assertIsNone(readability.script_runs([['', '']]))


def make_db(path, verses=60, greek_per_verse=8, linked_per_verse=None, morph='N-NSF'):
    """A tiny ows.sqlite: NT book Mat, `verses` verses of `greek_per_verse` content words; BSB links the first
    `linked_per_verse` of each verse."""
    con = sqlite3.connect(path)
    con.execute('CREATE TABLE word (id INTEGER PRIMARY KEY, book TEXT, bookno INT, ch INT, vs INT, wn INT, greek TEXT,'
                ' translit TEXT, gloss_en TEXT, skey TEXT, strongs TEXT, morph TEXT, lemma TEXT, lex_gloss TEXT,'
                ' editions TEXT, meaning_var TEXT, spelling_var TEXT)')
    con.execute('CREATE TABLE rendering (word_id INT, version TEXT, english TEXT, norm TEXT)')
    wid = 0
    for v in range(1, verses + 1):
        for n in range(greek_per_verse):
            wid += 1
            m = morph if n % 4 else 'CONJ'  # every fourth word is a conjunction: not a content word
            con.execute('INSERT INTO word VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                        (wid, 'Mat', 0, 1, v, n + 1, 'x', '', '', '', '', m, '', '', 'NA28', '', ''))
            if linked_per_verse is None or n < linked_per_verse:
                con.execute('INSERT INTO rendering VALUES (?,?,?,?)', (wid, 'BSB', '[the] word' if n == 0 else 'word', 'word'))
    con.commit()
    con.close()


class GreekPointers(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.db = os.path.join(self.tmp, 'ows.sqlite')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_unlinked_content_words_only(self):
        make_db(self.db, verses=60, greek_per_verse=8, linked_per_verse=4)
        out = faithfulness.omission_pointers('BSB', self.db)
        self.assertEqual(out['status'], 'measured')
        # 8 words per verse, positions 0,4 are conjunctions (n % 4 == 0): content words are 1,2,3,5,6,7; links cover 0..3,
        # so unlinked content words are 5,6,7 = 3 of 6 per verse
        self.assertEqual(out['greek_content_words'], 360)
        self.assertEqual(out['unlinked_content_words'], 180)
        self.assertEqual(out['unlinked_share'], 0.5)
        self.assertEqual(out['most_unlinked_verses'][0]['unlinked'], 3)

    def test_missing_db_is_not_zero(self):
        out = faithfulness.omission_pointers('BSB', os.path.join(self.tmp, 'none.sqlite'))
        self.assertEqual(out['status'], 'not measured')
        self.assertNotIn('unlinked_share', out)

    def test_bracketed_additions_share(self):
        make_db(self.db, verses=3, greek_per_verse=4)
        out = faithfulness.bracketed_additions('BSB', self.db)
        self.assertEqual(out['status'], 'measured')
        self.assertTrue(0 < out['share'] < 1)
        self.assertEqual(faithfulness.bracketed_additions('ULT', self.db)['status'], 'not measured')

    def test_length_ratio_flags_the_odd_verse_and_holds_no_text(self):
        make_db(self.db, verses=60, greek_per_verse=8)
        text = {refs.fmt('Mat', 1, v): {'text': ' '.join(['word'] * 10)} for v in range(1, 61)}
        text['Mat.1.7'] = {'text': 'word'}  # far too short
        text['Mat.1.9'] = {'text': ' '.join(['word'] * 60)}  # far too long
        out = faithfulness.length_ratio_pointers(text, 'en', self.db)
        self.assertEqual(out['status'], 'measured')
        self.assertEqual(out['shortest'][0]['ref'], 'Mat.1.7')
        self.assertEqual(out['longest'][0]['ref'], 'Mat.1.9')
        self.assertEqual(out['unit'], 'words')
        self.assertNotIn('word word', json.dumps(out))

    def test_length_ratio_needs_enough_verses(self):
        make_db(self.db, verses=60, greek_per_verse=8)
        out = faithfulness.length_ratio_pointers({'Mat.1.1': {'text': 'a b c'}}, 'en', self.db)
        self.assertEqual(out['status'], 'not measured')

    def test_japanese_length_counts_characters(self):
        make_db(self.db, verses=60, greek_per_verse=8)
        text = {refs.fmt('Mat', 1, v): {'text': '神は愛です。' * 3} for v in range(1, 61)}
        out = faithfulness.length_ratio_pointers(text, 'ja', self.db)
        self.assertEqual(out['unit'], 'characters')


class ReviewImport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.out = os.path.join(self.tmp, 'reviews')
        self.item = textio.load_json('creeds.json')['items'][0]

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def sheet(self, rows):
        p = os.path.join(self.tmp, 'filled.csv')
        cols = ['set', 'item', 'ref', 'target', 'groundtruth_status', 'keep', 'allowed_ambiguity', 'text',
                'keyword_hint', 'answer', 'note', 'reviewer', 'date']
        with open(p, 'w', encoding='utf8', newline='') as f:
            w = csv.DictWriter(f, cols)
            w.writeheader()
            for r in rows:
                base = {'set': 'creeds', 'item': self.item['id'], 'ref': self.item['ref'], 'target': 'kjv'}
                base.update(r)
                w.writerow(base)
        return p

    def test_sheet_carries_the_draft_label(self):
        rows = review.build_rows([textio.load_target('kjv')], {'kjv': {}}, ('creeds',))
        p = review.write_sheet(rows, os.path.join(self.tmp, 's.csv'), private=False)
        with open(p, encoding='utf8') as f:
            first = f.readline()
            self.assertIn('groundtruth_status', first)
            self.assertIn(review.DRAFT_LABEL, f.read())

    def test_good_sheet_is_recorded_and_summarised(self):
        p = self.sheet([{'answer': 'yes', 'reviewer': 'AB', 'date': '2026-12-01'}])
        n, problems = review.import_sheet(p, reviews_dir=self.out)
        self.assertEqual((n, problems), (1, []))
        with open(os.path.join(self.out, 'kjv.json'), encoding='utf8') as f:
            data = json.load(f)
        self.assertEqual(data['reviews'][0]['item'], self.item['id'])
        self.assertEqual(data['reviews'][0]['reviewer'], 'AB')

    def test_importing_twice_does_not_duplicate(self):
        p = self.sheet([{'answer': 'yes', 'reviewer': 'AB', 'date': '2026-12-01'}])
        review.import_sheet(p, reviews_dir=self.out)
        review.import_sheet(p, reviews_dir=self.out)
        with open(os.path.join(self.out, 'kjv.json'), encoding='utf8') as f:
            self.assertEqual(len(json.load(f)['reviews']), 1)

    def test_blank_rows_and_prefilled_na_are_skipped(self):
        p = self.sheet([{'answer': ''}, {'answer': 'na'}])
        self.assertEqual(review.import_sheet(p, reviews_dir=self.out, dry_run=True), (0, []))

    def test_one_bad_row_rejects_the_whole_sheet(self):
        p = self.sheet([{'answer': 'yes', 'reviewer': 'AB'},
                        {'answer': 'no', 'reviewer': 'AB', 'note': ''},
                        {'item': 'cr-nope', 'answer': 'yes', 'reviewer': 'AB'},
                        {'answer': 'maybe', 'reviewer': 'AB'},
                        {'answer': 'yes', 'reviewer': ''}])
        n, problems = review.import_sheet(p, reviews_dir=self.out)
        self.assertEqual(len(problems), 4)
        self.assertFalse(os.path.exists(self.out))

    def test_reviewer_flag_fills_the_column(self):
        p = self.sheet([{'answer': 'yes'}])
        n, problems = review.import_sheet(p, reviews_dir=self.out, reviewer='CD', date='2026-12-02')
        self.assertEqual(problems, [])
        with open(os.path.join(self.out, 'kjv.json'), encoding='utf8') as f:
            r = json.load(f)['reviews'][0]
        self.assertEqual((r['reviewer'], r['date']), ('CD', '2026-12-02'))


class DraftSection(unittest.TestCase):
    def test_switch_is_off_and_page_is_unchanged(self):
        self.assertFalse(bench_section.SHOW_BENCH_RESULTS)
        self.assertEqual(bench_section.apply('<h2>Who decides</h2>'), '<h2>Who decides</h2>')
        self.assertEqual(bench_section.ja_strings(), {})

    def test_only_open_full_translations_of_the_current_engine_are_listed(self):
        ids = {r['id'] for r in bench_section.load_results()}
        self.assertTrue(ids)
        for blocked in ('kougo', 'net', 'stepano', 'mts-pilot-en-general', 'mts-pilot-ja-seeker', 'nlt', 'nkjv', 'csb'):
            self.assertNotIn(blocked, ids)
        for r in bench_section.load_results():
            self.assertTrue(r['can_publish_text'])

    def test_section_has_six_dimensions_no_sum_no_verdict_words_no_dashes(self):
        sec = bench_section.section()
        for dim in ('Readability', 'Usability', 'Preservation of the original context', 'Target context',
                    'Faithfulness', 'Possible doctrinal error'):
            self.assertIn('<h4>%s</h4>' % dim, sec)
        low = sec.lower()
        for word in ('best', 'worst', 'rank', 'score of', 'total', 'winner', 'better', 'recommended', 'approved', 'safe'):
            self.assertNotIn(word, low, word)
        self.assertNotIn(chr(0x2014), sec)
        self.assertNotIn(chr(0x2013), sec)
        self.assertEqual(sec.count('Not rated yet. Only people can answer this.'), len(bench_section.load_results()))

    def test_section_holds_no_verse_text_and_every_visible_string_has_japanese(self):
        import re
        sec = bench_section.section()
        texts = set(re.findall(r'>([^<>]+)<', re.sub(r'<style>.*?</style>', '', sec, flags=re.S)))
        for t in texts:
            t = t.strip()
            if not t or re.fullmatch(r'[\d.%]+', t):
                continue
            if t in ('Berean Standard Bible', 'World English Bible'):
                continue
            if t in bench_section.JA or t == 'Sources and licences':
                continue
            # card titles are translation names (a name, not a string to translate); everything else needs a Japanese line
            names = {r['name'] for r in bench_section.load_results()}
            self.assertIn(t, names, t)

    def test_apply_when_on_adds_section_and_rewords_two_lines(self):
        page = ('<p>What exists today: this proposal, the six dimensions below, and the open questions. No ratings are '
                'published here.</p><li>A rating is published only together with its ground truths, its method and their '
                'sources, so it can be checked and repeated. No rating is published yet.</li><h2>Who decides</h2>')
        bench_section.SHOW_BENCH_RESULTS = True
        try:
            out = bench_section.apply(page)
            self.assertIn('Draft numbers so far', out)
            self.assertNotIn('No ratings are published here', out)
            self.assertNotIn('No rating is published yet', out)
            self.assertLess(out.index('Draft numbers so far'), out.index('<h2>Who decides</h2>'))
            self.assertIn('Draft numbers so far', bench_section.ja_strings())
        finally:
            bench_section.SHOW_BENCH_RESULTS = False


class CommittedResults(unittest.TestCase):
    def test_new_results_carry_pointers_by_reference_only(self):
        p = os.path.join(ROOT, 'bench', 'text', 'results', 'bsb.json')
        if not os.path.exists(p):
            self.skipTest('no results')
        with open(p, encoding='utf8') as f:
            r = json.load(f)
        fa = r['dimensions']['faithfulness']
        self.assertEqual(fa['omission_pointers']['status'], 'measured')
        for row in fa['omission_pointers']['most_unlinked_verses']:
            self.assertEqual(set(row), {'ref', 'unlinked', 'greek_content_words'})
        for k in ('shortest', 'longest'):
            for row in fa['length_ratio_pointers'][k]:
                self.assertEqual(set(row), {'ref', 'z', 'size', 'greek_words'})


if __name__ == '__main__':
    unittest.main()
