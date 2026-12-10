"""The UBS dictionary senses (scripts/export_ubs.py): text only, no comments, in their own share-alike folder."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import export_ubs  # noqa: E402


class UbsSenses(unittest.TestCase):
    def test_link_markup_becomes_plain_words(self):
        self.assertEqual(export_ubs.plain('(derivative of {L:ἀγαπάω<SDBG:ἀγαπάω:000000>}[a] ‘to love,’) see {S:06602000300012} {N:001}'),
                         '(derivative of ἀγαπάω ‘to love,’) see')
        self.assertEqual(export_ubs.plain('= woman, also known as {L:Abigal<SDBH:אֲבִיגַל>}; {A:ABD}'), '= woman, also known as Abigal')

    def test_comments_and_machine_made_senses_are_left_out(self):
        entry = {'StrongCodes': ['G0025'], 'BaseForms': [{'LEXMeanings': [
            {'LEXEntryCode': '25.43', 'LEXSubDomains': [{'Domain': 'Love'}], 'LEXReferences': ['a', 'b'],
             'LEXSenses': [{'LanguageCode': 'en', 'DefinitionShort': 'to have love', 'Glosses': ['to love'], 'Comments': 'NIV says something'}]},
            {'LEXDomains': [{'Domain': 'Other'}], 'LEXSenses': [{'LanguageCode': 'en', 'AIGenerated': True, 'DefinitionShort': 'machine', 'Glosses': ['x']}]}]}]}
        entry['BaseForms'][0]['LEXMeanings'][0]['LEXReferences'] = ['04300301600020', '04300301600022', '04001500200004']
        self.assertEqual(export_ubs.senses(entry, 'g'), [['Love', 'to have love', ['to love'], 2, '25.43', export_ubs.pack([15002, 3003016])]])

    def test_verses_are_counted_once_in_the_page_book_order(self):
        self.assertEqual(export_ubs.verses(['04000100100002', '04000100100004', '06602202100010', '00100100100002'], 'g'), [1001, 26022021])
        self.assertEqual(export_ubs.verses(['00100100100002', '04000100100002'], 'h'), [1001])
        self.assertEqual(export_ubs.pack([1001, 1005, 1000036]), 'rt.4.leuv')

    def test_the_built_folder_says_its_licence(self):
        for folder in ('word-study', 'hebrew'):
            p = os.path.join(ROOT, 'site', folder, 'ubs', 'LICENSE.txt')
            if os.path.exists(os.path.dirname(p)):
                self.assertIn('CC BY-SA 4.0', open(p, encoding='utf8').read())


if __name__ == '__main__':
    unittest.main()
