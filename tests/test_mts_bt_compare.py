"""mts/bt_compare.py: a back-translation line held against the Greek negators of its verse, and a majority of three."""
import os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import bt_compare  # noqa: E402
import render  # noqa: E402

RUN = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.14-21.ja-mikawa-west.final-v1')
BT = os.path.join(MTS, 'pilot', 'noise', 'bt', 'west')


def bt(lines):
    return {'verses': [{'n': str(i + 1), 'back_translation': t, 'unclear_words': []} for i, t in enumerate(lines)]}


class BackTranslator(unittest.TestCase):
    def test_greek_negators_of_john_3_14_21(self):
        self.assertEqual(bt_compare.greek_negators(RUN), [0, 1, 1, 1, 3, 0, 2, 0])

    def test_a_lost_not_is_an_error(self):
        greek = [0, 2]
        self.assertEqual(bt_compare.errors(bt(['x', "they do not come, so that it is not seen"]), greek), [])
        self.assertEqual(bt_compare.errors(bt(['x', 'they do not come, so that it is seen']), greek), [2])
        self.assertEqual(bt_compare.errors(bt(["it isn't", 'no, never']), greek), [1])

    def test_majority_takes_the_count_most_share(self):
        a, b, c = bt(['not seen']), bt(['seen']), bt(['not seen at all'])
        self.assertEqual(bt_compare.majority([a, b, c])['verses'][0]['back_translation'], 'not seen')
        self.assertEqual(bt_compare.majority([b, b, a])['verses'][0]['back_translation'], 'seen')

    def test_stored_samples(self):
        labelled = {}
        for name in sorted(os.listdir(BT)):
            if name.startswith(('qwen-', 'sonnet-')) and name.endswith('.json'):
                with open(os.path.join(BT, name), encoding='utf-8') as f:
                    labelled[name[:-5]] = render.parse_json_reply(f.read())
        res = bt_compare.compare(RUN, labelled)
        self.assertEqual(res['single_by_model']['sonnet']['answers_without_error'], 3)
        self.assertTrue(all(e in ([], [7]) for e in res['single'].values()))  # every error found is the lost "not" of 3:20


if __name__ == '__main__':
    unittest.main()
