"""Gospel Japanese (frontends/gospel-japanese): lessons hold together, verses come only from the checked verse cards."""
import json, os, re, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GJ = os.path.join(ROOT, 'frontends', 'gospel-japanese')
LESSONS = json.load(open(os.path.join(GJ, 'lessons.json'), encoding='utf8'))['lessons']
CARDS = {c['ref']: c for c in json.load(open(os.path.join(ROOT, 'frontends', 'workspace', 'cards.json'), encoding='utf8'))['cards']}
KANA = re.compile(r'^[぀-ヿ　-〿！-｠ー・ 、。]+$')


class TestLessons(unittest.TestCase):
    def test_five_lessons_with_both_languages(self):
        self.assertEqual(len(LESSONS), 5)
        for L in LESSONS:
            for k in ('title', 'goal', 'note'):
                self.assertTrue(L[k]['en'] and L[k]['ja'], (L['id'], k))
            self.assertNotIn('—', json.dumps(L, ensure_ascii=False))  # no em-dash anywhere

    def test_phrase_parts_join_back(self):
        ids = set()
        for L in LESSONS:
            for p in L['phrases']:
                self.assertNotIn(p['id'], ids); ids.add(p['id'])
                self.assertEqual(''.join(j for j, _ in p['parts']), p['ja'], p['id'])        # the tiles make the phrase
                self.assertEqual(' '.join(r for _, r in p['parts']), p['romaji'], p['id'])   # and its romaji
                self.assertRegex(p['kana'], KANA, p['id'])                                  # the reading is all kana
                self.assertEqual(p['checked_by'], p.get('checked_by', ''))                  # field present; empty = draft

    def test_verses_only_from_checked_cards(self):
        for L in LESSONS:
            for ref in L['verses']:
                self.assertIn(ref, CARDS)
                self.assertTrue(CARDS[ref]['checked_by'], ref)  # a person checked the card's pieces
        raw = open(os.path.join(GJ, 'lessons.json'), encoding='utf8').read()
        for c in CARDS.values():  # no verse is typed into the lessons; the build takes it from cards.json
            self.assertNotIn(''.join(p['ja'] for p in c['pieces'])[:12], raw, c['ref'])

    def test_built_page(self):
        f = os.path.join(ROOT, 'site', 'gospel-japanese', 'index.html')
        if not os.path.exists(f):
            self.skipTest('no site/ build')
        s = open(f, encoding='utf8').read()
        self.assertNotIn('__LESSONS__', s); self.assertNotIn('__CARDS__', s)
        self.assertIn('data-ows-control="big"', s); self.assertIn('data-lang="ja"', s)
        self.assertIn('Draft. The phrases', s)
        self.assertTrue(os.path.exists(os.path.join(ROOT, 'site', 'gospel-japanese', 'wanakana.min.js')))


if __name__ == '__main__':
    unittest.main()
