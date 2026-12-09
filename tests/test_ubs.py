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
        self.assertEqual(export_ubs.senses(entry), [['Love', 'to have love', ['to love'], 2, '25.43']])

    def test_the_built_folder_says_its_licence(self):
        for folder in ('word-study', 'hebrew'):
            p = os.path.join(ROOT, 'site', folder, 'ubs', 'LICENSE.txt')
            if os.path.exists(os.path.dirname(p)):
                self.assertIn('CC BY-SA 4.0', open(p, encoding='utf8').read())


if __name__ == '__main__':
    unittest.main()
