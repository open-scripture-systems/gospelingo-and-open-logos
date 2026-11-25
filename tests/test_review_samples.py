"""The 200-link review sample: how it is drawn, its parts, and how answers from its pages are counted."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import review_samples as rs  # noqa: E402
import settle_reviews as sr  # noqa: E402
import import_review_results as ir  # noqa: E402
import build_review_page as brp  # noqa: E402


def link(s, ja):
    return {'g': [1], 's': s.split(), 'ja': ja.split('…'), 'spans': [[0, 1]]}


class Draw(unittest.TestCase):
    def pool(self, n=400):
        return [('Jhn.1.%d' % (i // 4 + 1), link('G%04d' % i, '語%d' % i)) for i in range(n)]

    def test_population_follows_the_reader_rules(self):
        align = {'Jhn.1.1': {'links': [link('G0001', '言'), link('G3588', 'その'), link('G0002', 'は'), link('G0003', '神')]}}
        got = rs.population(align, {('Jhn.1.1', '神')}, 'G3588', {'は'})
        self.assertEqual([l['ja'] for _, l in got], [['言']])

    def test_superset_keeps_earlier_rows_and_numbers_the_rest_from_51(self):
        pool = self.pool()
        kept = {rs.key(*pool[10]): 3, rs.key(*pool[5]): 1, ('Act.1.1', 'G9999', '外'): 2}   # the last is not shown to readers
        pick = rs.draw(pool, kept, size=200, seed=7)
        self.assertEqual(len(pick), 200)
        self.assertEqual(len({rs.key(r, l) for r, l, _ in pick}), 200)
        self.assertEqual([n for _, _, n in pick[:2]], [1, 3])
        self.assertEqual([n for _, _, n in pick[2:4]], [51, 52])
        self.assertEqual(max(n for _, _, n in pick), 51 + 197)
        self.assertEqual(pick, rs.draw(pool, kept, size=200, seed=7))   # the seed fixes the sheet

    def test_parts_and_kinds(self):
        self.assertEqual([rs.part_of(i) for i in (0, 49, 50, 199)], ['200a', '200a', '200b', '200d'])
        self.assertEqual(rs.kind([{'m': 'N-NSM-P'}]), 'name')
        self.assertEqual(rs.kind([{'m': 'V-AAI-3S'}]), 'verb')
        self.assertEqual(rs.kind([{'m': 'N-GSF'}]), 'content')
        self.assertEqual(rs.kind([{'m': 'PREP'}]), 'function')
        self.assertEqual(rs.kind([{'m': 'PREP'}, {'m': 'N-DSM'}]), 'phrase')

    def test_wilson_interval(self):
        low, high = rs.wilson(6, 200)
        self.assertAlmostEqual(low, 0.0138, places=3)
        self.assertAlmostEqual(high, 0.0641, places=3)
        self.assertIsNone(rs.wilson(0, 0))


def row(text, name):
    return {'Timestamp': 't', 'Message': text, 'Page': 'kougo-review', 'Email (optional)': name}


SHEET = ([{'no': str(n), 'ref': 'Jhn.1.%d' % n, 'strongs': 'G%04d' % n, 'japanese_linked': '語%d' % n, 'part': '200a',
           'kind': 'verb', 'in200': '1'} for n in (1, 2, 51)] +
         [{'no': str(n), 'ref': 'Jhn.2.%d' % n, 'strongs': 'G%04d' % n, 'japanese_linked': '語%d' % n, 'part': '200b',
           'kind': 'name', 'in200': '1'} for n in (101, 102)])


class Settle200(unittest.TestCase):
    def test_two_parts_from_one_person_both_count(self):
        rows = [row('OWS-REVIEW|200a|Aoki|greek|d\n51|ok||', 'Aoki'), row('OWS-REVIEW|200b|Aoki|greek|d\n101|wrong||', 'Aoki')]
        s = sr.reconcile(rows, SHEET)
        self.assertEqual([r['verdict'] for r in s[51]['reviews']], ['ok'])
        self.assertEqual([r['verdict'] for r in s[101]['reviews']], ['wrong'])

    def test_a_part_answers_only_its_own_links(self):
        s = sr.reconcile([row('OWS-REVIEW|200b|Aoki|greek|d\n51|ok||\n101|ok||', 'Aoki')], SHEET)
        self.assertEqual(s[51]['reviews'], [])
        self.assertEqual(len(s[101]['reviews']), 1)

    def test_one_voice_per_person_per_link_across_pages(self):
        rows = [row('OWS-REVIEW|1|Aoki|greek|d\n1|ok||', 'Aoki'), row('OWS-REVIEW|200a|Aoki|greek|d\n1|ok||', 'Aoki')]
        self.assertEqual(len(sr.reconcile(rows, SHEET)[1]['reviews']), 1)

    def test_rate_of_the_200_with_interval(self):
        rows = [row('OWS-REVIEW|200a|Aoki|greek|d\n1|ok||\n2|ok||\n51|wrong||', 'Aoki'),
                row('OWS-REVIEW|200a|Baba|greek|d\n1|ok||\n2|ok||\n51|wrong||', 'Baba')]
        n = sr.numbers(sr.reconcile(rows, SHEET))['sample_200']
        self.assertEqual((n['links'], n['decided'], n['wrong']), (5, 3, 1))
        self.assertEqual(n['interval_95'], rs.wilson(1, 3))
        self.assertEqual(n['by_kind_rough'], {'verb': [1, 3]})


class Pages(unittest.TestCase):
    def test_import_file_names(self):
        self.assertEqual(ir.out_name('Aoki', 'greek', '1'), ir.out_name('Aoki', 'greek', '1'))
        self.assertNotEqual(ir.out_name('Aoki', 'greek', '1'), ir.out_name('Aoki', 'greek', '200a'))
        self.assertNotEqual(ir.out_name('Aoki', 'greek', '200a'), ir.out_name('Aoki', 'greek', '200b'))

    def test_part_page_has_its_own_key_header_and_heading(self):
        page = brp.part_page(brp.TEMPLATE.read_text(encoding='utf-8'), '200c')
        self.assertIn("var KEY = 'kougo-review-200c';", page)
        self.assertIn("'OWS-REVIEW|200c|'", page)
        self.assertIn("sheet: '200c'", page)
        self.assertIn('第3部 / 全4部', page)
        self.assertNotIn('kougo-review-v1', page)


if __name__ == '__main__':
    unittest.main()
