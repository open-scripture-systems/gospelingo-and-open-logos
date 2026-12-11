"""The review sets of the verifier page (mts/review_sets.py): screen text and the home-dialect drafts."""
import json, os, re, sys, tempfile, shutil, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'mts'))
import review_sets  # noqa: E402


class TestReviewSets(unittest.TestCase):
    def test_screen_text_is_every_pair_and_a_draft(self):
        items = review_sets.ui_items()
        self.assertGreater(len(items), 200)
        self.assertEqual(len({i['id'] for i in items}), len(items))
        self.assertTrue(all(i['state'] == 'draft' and i['set'] == 'ui' and i['text'] and i['meaning'] for i in items))
        by = {i['id']: i for i in items}
        self.assertEqual(by['ui:index:q1']['text'], '何を学びますか？')
        self.assertEqual(by['ui:index:q1']['where']['ja'], '画面のことば：はじめの設定')

    def test_checks_follow_the_profile_and_the_key_terms(self):
        terms = [{'english': 'God', 'rendering': '神', 'match': '神'}]
        line = lambda en, ja: review_sets.ui_checks({'en': en, 'ja': ja}, terms)
        self.assertEqual(line('Read it.', '読んでください。'), [])
        self.assertTrue(line('Read it every day.', '毎日これを必ず読むのだ。'))  # not です・ます
        self.assertTrue(line('God loves you.', 'あなたは愛されています。'))  # the key term is missing
        self.assertTrue(line('Save', 'Save'))
        self.assertTrue(line('Back', '戻る' + chr(0x2014)))

    def test_dialect_sets_read_the_hand_over_and_refuse_a_withheld_run(self):
        self.assertEqual(set(review_sets.RUNS), {'nagoya', 'mikawa', 'osaka', 'mikawaeast', 'nagoyamarkbook', 'nagoyamarkhome'})
        self.assertTrue(all(re.fullmatch('[a-z]+', k) for k in review_sets.RUNS))  # the verifier page reads ?set=([a-z]+)
        self.assertEqual(review_sets.RUNS['osaka'][0], 'Jhn.3.14-21.ja-osaka.modern')  # register modern mixed, its gate open
        shown = review_sets.sets()[1]
        for name in review_sets.RUNS:
            self.assertEqual(name in shown, not review_sets.withheld(name), name)  # a withheld run is left out of the page
            if review_sets.withheld(name):
                with self.assertRaises(AssertionError):
                    review_sets.dialect_items(name)
                continue
            items, info = review_sets.dialect_items(name)
            verses = [i for i in items if i['kind'] == 'dialect']
            self.assertEqual(len(verses), 7 if review_sets.RUNS[name][0].startswith('Mrk.1.9-15') else 8)
            self.assertTrue(all(i['meaning'] and i['state'] == 'draft' for i in verses))
            self.assertTrue(info['label']['native'])
        tmp = tempfile.mkdtemp()
        try:
            run = review_sets.RUNS['nagoya'][0]
            os.makedirs(os.path.join(tmp, run))
            with open(os.path.join(review_sets.HERE, 'pilot', 'runs', run, 'HANDOVER.json'), encoding='utf8') as f:
                d = json.load(f)
            d['withheld'], d['withheld_because'] = True, 'test'
            with open(os.path.join(tmp, run, 'HANDOVER.json'), 'w', encoding='utf8') as f:
                json.dump(d, f)
            with self.assertRaises(AssertionError):
                review_sets.dialect_items('nagoya', runs=tmp)
        finally:
            shutil.rmtree(tmp)

    def test_every_shown_question_has_answers_to_pick(self):
        """Each question of a shown dialect set offers the answers it names (QUESTION-OPTIONS.json), written against its
        current text: a question that changed, or a new one, fails here until its options are written."""
        dash = re.compile('[%s]' % ''.join(review_sets.DASHES))
        for name in review_sets.RUNS:
            if review_sets.withheld(name):
                continue
            items, _ = review_sets.dialect_items(name)
            qs = [i for i in items if i['kind'] == 'question']
            self.assertTrue(qs, name)
            for q in qs:
                self.assertGreaterEqual(len(q['options']), 2, q['id'])
                self.assertEqual(len(set(q['options'])), len(q['options']), q['id'])
                self.assertFalse(any(dash.search(o) for o in q['options']), q['id'])
                self.assertFalse(any(o in ('わからない', 'その他') for o in q['options']), q['id'])  # the page adds those two
        verses = [i for i in review_sets.dialect_items('osaka')[0] if i['kind'] == 'dialect']
        self.assertTrue(all('options' not in i for i in verses))


if __name__ == '__main__':
    unittest.main()
