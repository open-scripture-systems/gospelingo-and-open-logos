"""The Screen Guide (lab/screen-guide/): its data, built from bench/screen/data/, keeps every season and scene."""
import json, os, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import export_screen_guide  # noqa: E402


class ScreenGuide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.TemporaryDirectory()
        cls.idx = export_screen_guide.build(cls.dir.name)
        cls.works = {w['id']: w for w in cls.idx['works']}

    def season(self, work, n):
        return json.load(open(os.path.join(self.dir.name, '%s-s%d.json' % (work, n)), encoding='utf8'))

    def test_every_season_and_scene(self):  # the counts of the page Kentaro approved on 2026-11-25
        chosen = [(s['season'], s['scenes']) for s in self.works['the-chosen']['seasons']]
        self.assertEqual(chosen, [(1, 57), (2, 57), (3, 48), (4, 53), (5, 49), (6, 23)])
        t = self.season('testament', 1)
        self.assertEqual(sum(len(e['scenes']) for e in t['episodes'] if e['episode'] > 0), 63)
        self.assertEqual([len(e['scenes']) for e in t['episodes'] if e['episode'] == 0], [3])

    def test_scenes_are_complete_in_both_languages(self):
        for w in self.idx['works']:
            for s in w['seasons']:
                for e in self.season(w['id'], s['season'])['episodes']:
                    for sc in e['scenes']:
                        self.assertIn(sc['label'], export_screen_guide.LABELS)
                        self.assertTrue(sc['description'] and sc['description_ja'], sc['id'])
                        self.assertEqual(bool(sc.get('note')), bool(sc.get('note_ja')), sc['id'])
                        self.assertTrue(sc['sources'], sc['id'])

    def test_jesus_words_in_public_domain_text(self):  # no copyrighted translation (ESV, 新改訳) is copied
        for w in self.idx['works']:
            for s in w['seasons']:
                for e in self.season(w['id'], s['season'])['episodes']:
                    for sc in e['scenes']:
                        for j in sc.get('jesus', []):
                            if j.get('ref'):
                                self.assertEqual(j.get('text'), 'bsb/jpnm', (sc['id'], j['ref']))
                            else:
                                self.assertEqual(j['kind'], 'invented', sc['id'])
                                self.assertLess(len(j['saying'].split()), 25, sc['id'])  # a short summary of an added line

    def test_nothing_private_or_unfit(self):
        text = ''.join(open(os.path.join(self.dir.name, n), encoding='utf8').read() for n in os.listdir(self.dir.name))
        for bad in ('\u2014', 'K20', 'K5', 'built_by', 'drafter_suggests', 'claude-master-index'):
            self.assertNotIn(bad, text)

    def test_page_and_links(self):
        page = open(os.path.join(ROOT, 'frontends', 'home', 'lab-screen-guide.html'), encoding='utf8').read()
        self.assertIn('Under construction, beta', page)
        self.assertNotIn('\u2014', page)
        links = json.load(open(os.path.join(ROOT, 'links.json'), encoding='utf8'))
        for p in ('lab/screen-guide/', 'ja/lab/screen-guide/'):
            self.assertIn(p, links['permanent'])


if __name__ == '__main__':
    unittest.main()
