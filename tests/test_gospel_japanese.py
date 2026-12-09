"""Gospel Japanese (frontends/gospel-japanese): lessons hold together, verses come only from the checked verse cards."""
import json, os, re, shutil, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GJ = os.path.join(ROOT, 'frontends', 'gospel-japanese')
LESSONS = json.load(open(os.path.join(GJ, 'lessons.json'), encoding='utf8'))['lessons']
CARDS = {c['ref']: c for c in json.load(open(os.path.join(ROOT, 'frontends', 'workspace', 'cards.json'), encoding='utf8'))['cards']}
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import lesson_pack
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
                self.assertEqual(''.join(j for j, _ in p['parts']), p['text'], p['id'])             # the tiles make the phrase
                self.assertEqual(' '.join(r for _, r in p['parts']), p['pronunciation'], p['id'])   # and its romaji
                self.assertRegex(p['reading'], KANA, p['id'])                                      # the reading is all kana
                self.assertEqual(p['checked_by'], p.get('checked_by', ''))                          # field present; empty = draft

    def test_verses_only_from_the_cards_and_no_card_names_a_person(self):
        for L in LESSONS:
            for ref in L['verses']:
                self.assertIn(ref, CARDS)
        for ref, c in CARDS.items():
            # empty until a person has checked the card, then a role with a number; never a name (2026-12-07: four cards carried
            # a name that nobody had put there by their own hand)
            self.assertRegex(c['checked_by'], r'^$|^(speaker|reader|leader) \d+$', ref)
        raw = open(os.path.join(GJ, 'lessons.json'), encoding='utf8').read()
        for c in CARDS.values():  # no verse is typed into the lessons; the build takes it from cards.json
            self.assertNotIn(''.join(p['ja'] for p in c['pieces'])[:12], raw, c['ref'])

    def test_romaji_of_the_verses(self):
        """As a reader sees it: a space between words, the particles wa and o. WanaKana alone gave dakara,anatagatahakouinorinasai."""
        verses = {v['ref']: v['pieces'] for v in lesson_pack.with_cards(lesson_pack.load(lesson_pack.JAPANESE))['verses']}
        self.assertEqual({ref: ' / '.join(p['pronunciation'] for p in ps) for ref, ps in verses.items()}, {
            'Gen.1.1': 'hajime ni / kami wa / ten to / chi to o / souzou sareta',
            'Jhn.3.16': 'kami wa / sono hitorigo o / tamawatta hodo ni / kono yo o / aishite kudasatta / sore wa / miko o / '
                        'shinjiru mono ga / hitori mo / horobinaide / eien no inochi o / eru tame de aru',
            'Rom.6.23': 'tsumi no / shiharau / houshuu wa / shi de aru / shikashi / kami no / tamamono wa / watashitachi no / shu / '
                        'kirisuto iesu ni okeru / eien no / inochi de aru',
            'Mat.6.9': 'dakara, anatagata wa kou inorinasai / ten ni / imasu / warera no / chichi yo / mina ga / agameraremasu you ni'})

    @unittest.skipUnless(shutil.which('node'), 'node not installed')
    def test_romaji_says_what_the_checked_reading_says(self):
        """Letter for letter the reading on the card: only spaces, the comma, and the particles written as they sound may differ."""
        pieces = [p for v in lesson_pack.with_cards(lesson_pack.load(lesson_pack.JAPANESE))['verses'] for p in v['pieces']]
        js = "const w=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(x=>w.toRomaji(x))))"
        lib = os.path.join(ROOT, 'frontends', 'workspace', 'vendor', 'wanakana', 'wanakana.min.js')
        out = subprocess.run(['node', '-e', js, lib, json.dumps([p['reading'] for p in pieces])], capture_output=True, text=True, check=True).stdout
        letters = lambda s: re.sub(r'[^a-z]', '', s)
        for p, plain in zip(pieces, json.loads(out)):
            kana = ' '.join({'wa': 'ha', 'o': 'wo', 'e': 'he'}.get(w, w) for w in p['pronunciation'].split())
            self.assertEqual(letters(kana), letters(plain), p['text'])

    def test_built_page(self):
        f = os.path.join(ROOT, 'site', 'gospel-japanese', 'index.html')
        if not os.path.exists(f):
            self.skipTest('no site/ build')
        s = open(f, encoding='utf8').read()
        self.assertNotIn('__LESSONS__', s); self.assertNotIn('__PRONOUNCE__', s)
        self.assertIn('data-ows-control="big"', s); self.assertIn('data-lang="ja"', s)
        self.assertIn('The phrases, romaji and notes were reviewed by the maintainer', s)  # the draft label came off on 2026-12-09
        self.assertTrue(os.path.exists(os.path.join(ROOT, 'site', 'gospel-japanese', 'wanakana.min.js')))


if __name__ == '__main__':
    unittest.main()
