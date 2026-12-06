"""mts/noise.py: the spread of a checker's counts over repeated answers, and the majority of three."""
import json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import noise  # noqa: E402


def ans(statuses, majors=()):
    return {'units': [{'id': 'u%d' % i, 'status': s, 'why': ''} for i, s in enumerate(statuses)], 'added_meaning': [],
            'findings': [{'ref': r, 'severity': 'major', 'problem': 'p'} for r in majors]}


class Noise(unittest.TestCase):
    def test_verses_of(self):
        self.assertEqual(noise.verses_of('Jhn.3.16'), ['Jhn.3.16'])
        self.assertEqual(noise.verses_of('Jhn.3.16, Jhn.3.17'), ['Jhn.3.16', 'Jhn.3.17'])
        self.assertEqual(noise.verses_of('Mrk.1.10; Mrk.1.12'), ['Mrk.1.10', 'Mrk.1.12'])
        self.assertEqual(noise.verses_of('Jhn.3.19-21'), ['Jhn.3.19', 'Jhn.3.20', 'Jhn.3.21'])
        self.assertEqual(noise.verses_of('line 3'), [])

    def test_majority_of_three(self):
        a = noise.reading(ans(['kept', 'kept', 'changed'], ['Jhn.3.16']))
        b = noise.reading(ans(['kept', 'unclear', 'kept'], ['Jhn.3.16', 'Jhn.3.17']))
        c = noise.reading(ans(['kept', 'changed', 'missing']))
        units, majors, _ = noise.majority([a, b, c])
        self.assertEqual(units, {'u0': 'kept', 'u1': 'unclear', 'u2': 'unclear'})  # u1 and u2 have no status given twice
        self.assertEqual(majors, {'Jhn.3.16'})  # two of three; Jhn.3.17 only once

    def test_stored_answers_measure(self):
        run = os.path.join(MTS, 'pilot', 'runs', 'Jhn.3.14-21.ja-nagoya.final-v1')
        folder = os.path.join(MTS, 'pilot', 'noise', 'Jhn.3.14-21.ja-nagoya.final-v1')
        paths = sorted(os.path.join(folder, n) for n in os.listdir(folder) if n.startswith('answer-'))
        res = noise.measure(run, paths)
        self.assertEqual(res['refused'], {})
        self.assertEqual(res['answers'], 6)
        with open(os.path.join(folder, 'RESULT.json'), encoding='utf-8') as f:
            self.assertEqual(json.load(f)['single'], res['single'])
        self.assertLessEqual(res['majority_of_three']['units_kept']['range'], res['single']['units_kept']['range'])


if __name__ == '__main__':
    unittest.main()
