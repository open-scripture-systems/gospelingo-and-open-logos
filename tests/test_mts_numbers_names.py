"""The number and name checks of the script role (mts/numbers_names.py, after Aquilla's N1, N2, P1 and P5) and the name list
mts/keyterms/ja-names.json. The drafts here are small made-up Japanese sentences, not Bible text."""
import json, os, re, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import numbers_names as nn  # noqa: E402
import pipeline as pl  # noqa: E402
import planted_errors  # noqa: E402

MRK = pl.load(os.path.join(MTS, 'pilot', 'stage_b', 'Mrk.1.1-15.json'))
TABLE = nn.load_names('ja')


def words(ref, sb=MRK):
    v = next(v for v in sb['verses'] if v['ref'] == ref)
    return [w for c in v['stage_b']['clauses'] for w in c['words']]


def w(strong, greek='x', sense='', morph='A-NUI'):
    """A made-up TAGNT word."""
    return {'strong': strong, 'greek': greek, 'lemma': greek, 'sense': sense, 'gloss_in_context': sense, 'morph': morph}


def cats(found):
    return [(f['category'], f['draft_words']) for f in found]


class GreekNumbers(unittest.TestCase):
    def test_forty_days_in_mark_1_13(self):
        self.assertEqual([(f['kind'], f['value']) for f in nn.greek_numbers(words('Mrk.1.13'))], [('cardinal', 40)])

    def test_a_number_of_several_words_is_one_number(self):
        fish = [w('G1540', 'ἑκατὸν'), w('G4004', 'πεντήκοντα'), w('G5140', 'τριῶν', morph='A-GPM')]  # John 21:11
        f, = nn.greek_numbers(fish)
        self.assertEqual((f['value'], f['parts']), (153, [100, 50, 3]))
        years = [w('G5062'), w('G2532', morph='CONJ'), w('G1803')]  # forty and six (John 2:20)
        self.assertEqual([f['value'] for f in nn.greek_numbers(years)], [46])
        apart = [w('G1417'), w('G0444', morph='N-NPM'), w('G5140')]
        self.assertEqual([f['value'] for f in nn.greek_numbers(apart)], [2, 3])

    def test_multipliers_about_twice_and_ordinals(self):
        self.assertEqual(nn.greek_numbers([w('G1427'), w('G5505', morph='N-NPF')])[0]['value'], 12000)  # twelve thousands
        self.assertEqual(nn.greek_numbers([w('G5505', morph='N-NPF')]), [])  # thousands alone are vague
        f, = nn.greek_numbers([w('G5613', morph='PRT'), w('G4000', morph='A-NPM')])
        self.assertEqual((f['value'], f['approximate']), (5000, True))
        self.assertEqual([f['value'] for f in nn.greek_numbers([w('G1417'), w('G1417')])], [2])  # two by two
        self.assertEqual([(f['kind'], f['value']) for f in nn.greek_numbers([w('G1623', morph='A-NSF')])], [('ordinal', 6)])

    def test_a_lone_one_that_is_no_count(self):
        self.assertEqual(nn.greek_numbers([w('G1520', sense='alone', morph='A-NSM')]), [])
        f, = nn.greek_numbers([w('G1520', sense='one', morph='A-NSM')])
        self.assertTrue(f['indefinite'])
        self.assertFalse(any(f['value'] == 1 and f['kind'] == 'cardinal' for f in nn.greek_numbers(words('Mrk.1.13'))))


class JapaneseNumbers(unittest.TestCase):
    def test_kanji_digits_and_groups(self):
        self.assertEqual([v for v, _ in nn.japanese_numbers('百五十三匹')], [153])
        self.assertEqual([v for v, _ in nn.japanese_numbers('十四万四千人')], [144000])
        self.assertEqual([v for v, _ in nn.japanese_numbers('四十六年と三日')], [46, 3])
        self.assertEqual([v for v, _ in nn.japanese_numbers('１５３匹')], [153])
        self.assertEqual(sorted(v for v, _ in nn.japanese_numbers('144,000人')), [0, 144, 144000])
        self.assertEqual([v for v, _ in nn.japanese_numbers('一万二千')], [12000])
        self.assertEqual(nn.japanese_numbers('光が来た。'), [])

    def test_a_number_is_found_as_a_whole_or_by_its_parts(self):
        fact = {'value': 153, 'parts': [100, 50, 3]}
        self.assertTrue(nn.writes_number('百五十三匹', fact))
        self.assertTrue(nn.writes_number('153匹', fact))
        self.assertFalse(nn.writes_number('百五十匹', fact))
        self.assertTrue(nn.writes_number('ふたりで', {'value': 2, 'parts': [2]}))

    def test_words_that_are_no_numbers(self):
        self.assertEqual(nn.extra_numbers(nn.masked('ひとり子を与えた。唯一の神。'), []), [])
        self.assertEqual(nn.extra_numbers(nn.masked('十字架につけた。万物を造った。百人隊長が来た。'), []), [])
        self.assertEqual(nn.extra_numbers(nn.masked('［十二人の］弟子'), []), [])  # bracketed words are declared as added
        self.assertEqual(nn.extra_numbers(nn.masked('二日目に七人が', ['七人']), []), [(2, '二')])
        self.assertEqual(nn.extra_numbers(nn.masked('それで十分だ。二度と来ない。'), []), [])

    def test_two_or_three_is_two_numbers(self):
        self.assertEqual([v for v, _ in nn.japanese_numbers('二三日たって、四五人が来た。')], [2, 3, 4, 5])
        self.assertEqual([v for v, _ in nn.japanese_numbers('三，四人')], [3, 4])  # a separator joins only decimal digits

    def test_the_groups_of_a_grouped_number_are_never_extra(self):
        fact = {'value': 144000, 'parts': [144000]}
        self.assertTrue(nn.writes_number('144,000人', fact))
        self.assertEqual(nn.extra_numbers('144,000人', [fact]), [])
        self.assertTrue(nn.writes_number('3,4', {'value': 4, 'parts': [4]}))  # a reading the text supports is not missed


class VerseFindings(unittest.TestCase):
    def test_forty_kept_dropped_and_another_added(self):
        ws = words('Mrk.1.13')
        found, counts = nn.verse_findings(ws, {'text': '荒れ野に四十日いた。'}, TABLE)
        self.assertEqual(cats(f for f in found if f['category'] == 'number'), [])
        self.assertEqual((counts['numbers_in_greek'], counts['numbers_found_in_draft']), (1, 1))
        found, _ = nn.verse_findings(ws, {'text': '荒れ野に長いあいだいた。'}, TABLE)
        self.assertEqual(cats(f for f in found if f['category'] == 'number'), [('number', '')])
        found, _ = nn.verse_findings(ws, {'text': '荒れ野に四十日いて、三日食べなかった。'}, TABLE)
        self.assertEqual(cats(f for f in found if f['category'] == 'number'), [('number', '三')])
        self.assertTrue(all(f['rule'] == 'P6' for f in found if f['category'] == 'number'))

    def test_both_and_twice_may_be_written_as_two(self):
        both = [w('G0297', 'ἀμφότεροι', 'both', 'A-NPM')]
        self.assertEqual(nn.verse_findings(both, {'text': '二人とも正しかった。'}, {})[0], [])
        self.assertEqual(len(nn.verse_findings([], {'text': '二人とも正しかった。'}, {})[0]), 1)
        self.assertEqual(nn.verse_findings([], {'text': '万軍の主が言われる。'}, {})[0], [])

    def test_the_sixth_hour_made_noon_is_a_question(self):
        found, _ = nn.verse_findings([w('G5610', morph='N-NSF'), w('G1623', 'ἕκτη', morph='A-NSF')], {'text': '昼の十二時ごろだった。'}, {})
        self.assertEqual(len(found), 2)  # the sixth is not there, and twelve is not in the Greek: a person decides (P6)

    def test_names_in_mark_1_9(self):
        ws = words('Mrk.1.9')
        good = 'そのころ、イエスはガリラヤのナザレから来て、ヨルダン川でヨハネからバプテスマを受けた。'
        found, counts = nn.verse_findings(ws, {'text': good}, TABLE)
        self.assertEqual([f for f in found if f['category'] == 'name'], [])
        self.assertEqual((counts['names_in_greek'], counts['names_found_in_draft']), (5, 5))
        found, _ = nn.verse_findings(ws, {'text': good.replace('ガリラヤの', '')}, TABLE)
        self.assertEqual([(f['category'], f['rule']) for f in found], [('name', 'P7')])
        self.assertIn('Galilee', found[0]['problem'])
        found, _ = nn.verse_findings(ws, {'text': good + 'モーセも見ていた。'}, TABLE)
        self.assertEqual(cats(found), [('name', 'モーセ')])

    def test_a_name_from_the_verse_next_door_and_a_bracketed_name_may_stand(self):
        ws = words('Mrk.1.9')
        text = 'そのころ、イエスはガリラヤのナザレから来て、ヨルダン川でヨハネからバプテスマを受けた。'
        self.assertEqual(nn.verse_findings(ws, {'text': text + 'ユダヤの人も。'}, TABLE, near={'G2449'})[0], [])
        self.assertEqual(nn.verse_findings(ws, {'text': text + '［ユダヤの］人も。'}, TABLE)[0], [])

    def test_a_katakana_name_inside_a_longer_word_is_not_that_name(self):
        self.assertEqual(nn.form_spans('ユダヤ人', 'ユダヤ'), [(0, 3)])
        self.assertEqual(nn.form_spans('ヨハネスブルク', 'ヨハネ'), [])
        self.assertEqual(nn.form_spans('イエス・キリスト', 'イエス'), [(0, 3)])

    def test_a_name_without_a_sourced_form_is_said_not_passed(self):
        found, counts = nn.verse_findings([w('G9999', 'Ζηνᾶς', 'Zenas', 'N-NSM-P')], {'text': 'ゼナス'}, TABLE)
        self.assertEqual(len(found), 1)
        self.assertIn('no sourced Japanese form', found[0]['problem'])
        self.assertEqual(counts['names_found_in_draft'], 0)

    def test_titles_are_left_to_the_key_terms(self):
        self.assertEqual(nn.greek_names(words('Mrk.1.13')), [])  # Satan is tagged as a title (-T)


class NameList(unittest.TestCase):
    PATH = os.path.join(MTS, 'keyterms', 'ja-names.json')

    def test_every_form_has_a_source(self):
        with open(self.PATH, encoding='utf-8') as f:
            raw = f.read()
        self.assertFalse(set(raw) & {chr(0x2014), chr(0x2013)})
        names = json.loads(raw)['names']
        self.assertEqual(len({n['strong'] for n in names}), len(names))
        for n in names:
            self.assertRegex(n['strong'], r'^G\d{4}$')
            self.assertTrue(n['forms'], n['strong'])
            for form in n['forms']:
                self.assertRegex(n['source'], r'%s in \d+ of \d+ verses \(for example [1-3]?[A-Za-z]+\.\d+\.\d+\)' % form)

    def test_the_key_terms_agree(self):
        for t in pl.load(os.path.join(MTS, 'keyterms', 'ja.json'))['terms']:
            for s in t['strong']:
                if s in TABLE:
                    self.assertIn(t['editions']['ja']['rendering'], TABLE[s]['forms'])

    @unittest.skipUnless(os.path.exists(os.path.join(ROOT, 'data', 'bench-texts', 'jpnm.jsonl')), 'the Freedom Bible text is not downloaded')
    def test_each_example_verse_has_the_form(self):
        with open(os.path.join(ROOT, 'data', 'bench-texts', 'jpnm.jsonl'), encoding='utf-8') as f:
            text = {x['ref']: x['text'] for x in map(json.loads, f)}
        for n in TABLE.values():
            for form, ref in re.findall(r'(\S+) in \d+ of \d+ verses \(for example (\S+)\)', n['source']):
                self.assertTrue(nn.form_spans(text[ref], form), (n['strong'], form, ref))


class ScriptRole(unittest.TestCase):
    RUN = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.16-21.ja-nagoya')

    def test_the_finished_runs_raise_nothing(self):
        for name in ('Jhn.3.16-21.ja-nagoya', 'Jhn.3.14-21.ja-nagoya', 'Jhn.3.14-21.ja-mikawa-west'):
            run = os.path.join(MTS, 'pilot', 'runs', name)
            got = pl.script_findings(run, pl.current_verses(run), pl.load(os.path.join(run, 'run.json')))
            self.assertEqual([f for f in got['findings'] if f['category'] in ('number', 'name')], [], name)
            self.assertEqual(got['counts']['names_in_greek'], got['counts']['names_found_in_draft'])

    def test_the_planted_number_and_name_are_found(self):
        rows = {what: found for what, _, found in planted_errors.run(self.RUN)}
        self.assertEqual(rows['a number is added: "whoever" becomes "the twelve who"'], ['number'])
        self.assertEqual(rows['a name is added: "his Son" becomes "Jesus"'], ['name'])


if __name__ == '__main__':
    unittest.main()
