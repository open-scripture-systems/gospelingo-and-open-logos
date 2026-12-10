"""Clear-Bible alignment import (scripts/import_clear_alignments.py): flags and output shape."""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import import_clear_alignments as ica  # noqa: E402


class ClearImport(unittest.TestCase):
    def test_content_word_on_a_lone_function_word_is_flagged(self):
        self.assertEqual(ica.flag('noun', ['la'], 'spa'), 'check')
        self.assertEqual(ica.flag('noun', ['la', 'sustancia'], 'spa'), '')
        self.assertEqual(ica.flag('verb', ['ES'], 'spa'), '')        # a form of ser is a real rendering
        self.assertEqual(ica.flag('det', ['la'], 'spa'), '')         # an article on an article is fine
        self.assertEqual(ica.flag('noun', ['la'], 'xxx'), '')        # no list for the language: nothing flagged

    def test_import_one_version_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = os.path.join(tmp, 'spa', 'T1')
            os.makedirs(folder)
            open(os.path.join(folder, 'SBLGNT-T1-manual.toml'), 'w').write(
                '[source]\nidentifier = "SBLGNT"\nlicense = "CC-BY-4.0"\n[target]\nidentifier = "T1"\nlicense = "Public domain"\n'
                '[alignment]\nidentifier = "SBLGNT-T1-manual"\ncopyright = "Copyright 2024 by X"\nlicense = "CC-BY-4.0"\nprocess = "manual"\n')
            json.dump({'records': [{'source': ['n43003016003'], 'target': ['43003016003']},
                                   {'source': ['n43003016006'], 'target': ['43003016006']}]},
                      open(os.path.join(folder, 'SBLGNT-T1-manual.json'), 'w'))
            open(os.path.join(folder, 'nt_T1.tsv'), 'w').write('id\tsource_verse\ttext\n43003016003\t43003016\tamó\n43003016006\t43003016\tla\n')
            mac = {'n43003016003': ('ἠγάπησεν', 'ἀγαπάω', 'G0025', 'verb'), 'n43003016006': ('κόσμον', 'κόσμος', 'G2889', 'noun')}
            old = ica.OUT
            ica.OUT = os.path.join(tmp, 'out')
            try:
                path, counts = ica.import_version(folder, mac)
            finally:
                ica.OUT = old
            d = json.load(open(path))
            self.assertEqual(d['verses']['43003016'][0], ['n43003016003', 'ἠγάπησεν', 'ἀγαπάω', 'G0025', ['amó'], ''])
            self.assertEqual(d['verses']['43003016'][1][5], 'check')
            self.assertEqual(counts['links'], 2)
            self.assertIn('Copyright 2024 by X', d['meta']['credit'])


if __name__ == '__main__':
    unittest.main()
