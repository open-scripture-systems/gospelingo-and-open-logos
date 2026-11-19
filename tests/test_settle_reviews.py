"""settle_reviews.py: reviews collected through the Google Form are compared, settled and turned into link states."""
import csv
import io
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import settle_reviews as sr  # noqa: E402


def row(page, text, contact='', ts='11/19/2026 10:00:00'):
    return {'Timestamp': ts, 'Message': '[口語訳 対応づけの確認]\n' + text, 'Page': page, 'Language': 'ja', 'Email (optional)': contact}


SHEET = [{'no': str(n), 'ref': 'Jhn.1.%d' % n, 'strongs': 'G%04d' % n, 'japanese_linked': '語%d' % n} for n in range(1, 8)]


class Settle(unittest.TestCase):
    def state(self, rows):
        return sr.reconcile(rows, SHEET)

    def test_statuses(self):
        rows = [
            row('kougo-review', 'OWS-REVIEW|1|Aoki|greek|2026-11-19\n1|ok||\n2|ok||\n3|wrong|別の語|\n4|ok||\n6|wrong||', 'Aoki'),
            row('kougo-review', 'OWS-REVIEW|1|Baba|gloss|2026-11-19\n1|ok||\n2|wrong||\n3|wrong||\n5|ok||\n6|wrong||', 'Baba'),
            row('kougo-review', 'OWS-REVIEW|1|Chiba|gloss|2026-11-19\n5|ok||', 'Chiba'),
            row('kougo-review', 'OWS-REVIEW|1|test|gloss|2026-11-18\n7|ok||', 'テスト（K20 M4 Pro、消してよい）'),
            row('feedback', 'not a review'),
        ]
        s = self.state(rows)
        self.assertEqual(s[1]['status'], 'agreed')         # two right, one reads Greek
        self.assertEqual(s[2]['status'], 'disagree')       # right against wrong: to the settle queue
        self.assertEqual(s[3]['status'], 'agreed-wrong')
        self.assertEqual(s[4]['status'], 'needs-more')     # one reviewer
        self.assertEqual(s[5]['status'], 'needs-greek')    # two agree, nobody read the Greek
        self.assertEqual(s[6]['final'], 'wrong')
        self.assertEqual(s[7]['status'], 'needs-more')     # the test row is ignored

    def test_latest_submission_wins_and_settle_is_final(self):
        rows = [
            row('kougo-review', 'OWS-REVIEW|1|Aoki|greek|2026-11-19\n2|wrong||', 'Aoki'),
            row('kougo-review', 'OWS-REVIEW|1|Aoki|greek|2026-11-20\n2|ok||', 'Aoki'),     # corrected: replaces the first
            row('kougo-review', 'OWS-REVIEW|1|Baba|greek|2026-11-19\n2|wrong||', 'Baba'),
        ]
        self.assertEqual(self.state(rows)[2]['status'], 'disagree')
        rows.append(row('kougo-settle', 'OWS-SETTLE|1|Doi|2026-11-21\n2|ok||article as subject', 'Doi'))
        s = self.state(rows)
        self.assertEqual((s[2]['status'], s[2]['final'], s[2]['settled_by']), ('settled', 'ok', 'Doi'))

    def test_numbers(self):
        rows = [
            row('kougo-review', 'OWS-REVIEW|1|Aoki|greek|d\n1|ok||\n2|ok||\n3|wrong||', 'Aoki'),
            row('kougo-review', 'OWS-REVIEW|1|Baba|greek|d\n1|ok||\n2|wrong||\n3|wrong||', 'Baba'),
        ]
        n = sr.numbers(self.state(rows))
        self.assertEqual(n['two_greek_readers'], 3)
        self.assertAlmostEqual(n['agreement'], 2 / 3)
        self.assertEqual((n['decided'], n['wrong']), (2, 1))
