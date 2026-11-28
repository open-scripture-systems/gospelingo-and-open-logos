"""scripts/mts_preview.py: one MTS pilot passage for the Translation System page, behind one switch that is off.

Showing MTS draft text in public is Kentaro's decision (mts/METHOD.md), so the first test is that the switch is off
and the page is left alone.
"""
import json, os, re, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import mts_preview  # noqa: E402

PAGE = os.path.join(ROOT, 'frontends', 'home', 'lab-system.html')


class Switch(unittest.TestCase):
    def test_switch_is_off(self):
        self.assertIs(mts_preview.SHOW, False)

    def test_page_unchanged_while_off(self):
        page = open(PAGE, encoding='utf-8').read()
        self.assertEqual(mts_preview.insert(page), page)

    def test_built_page_has_no_mts_text_while_off(self):
        built = os.path.join(ROOT, 'site', 'lab', 'translation-system', 'index.html')
        if not os.path.exists(built):
            self.skipTest('site not built')
        s = open(built, encoding='utf-8').read()
        self.assertNotIn('id="trial"', s)
        self.assertNotIn('Ἐπειδήπερ', s)

    def test_bench_target_still_says_no_publishing(self):
        for name in ('mts-pilot-en-general.json', 'mts-pilot-ja-seeker.json'):
            meta = json.load(open(os.path.join(ROOT, 'mts', 'pilot', 'bench-targets', name), encoding='utf-8'))
            self.assertIs(meta['can_publish_text'], False)


class WhenOn(unittest.TestCase):
    """What would be shown if Kentaro says yes (the switch is turned on only inside this test)."""

    @classmethod
    def setUpClass(cls):
        cls.section = mts_preview.section()

    def test_labels_and_review_state(self):
        s = self.section
        self.assertIn('Draft. Not Scripture.', s)
        self.assertIn('下書きです。聖書本文ではありません。', s)
        self.assertEqual(s.count('Reviewed by: '), 4)
        self.assertEqual(s.count('nobody yet'), 4)
        self.assertEqual(s.count('class="ows-label ows-label-draft"><span class="ows-en">Draft</span>'), 8)  # 4 verses x 2 readers

    def test_greek_notes_and_drafts_for_every_verse(self):
        s = self.section
        for ref in ('Luke 1:1', 'Luke 1:2', 'Luke 1:3', 'Luke 1:4'):
            self.assertIn('<h3>%s</h3>' % ref, s)
        self.assertEqual(s.count('<p lang="grc">'), 4)
        self.assertIn('Θεόφιλε', s)
        self.assertIn('most excellent Theophilus', s)
        notes = json.load(open(os.path.join(ROOT, 'mts', 'context_notes.json'), encoding='utf-8'))['by_ref']
        n = sum(len(notes['Luk.1.%d' % i]) for i in range(1, 5))
        self.assertEqual(s.count('<li><p><b>'), n)
        self.assertEqual(s.count('creativecommons.org/licenses/'), n)

    def test_added_words_stay_marked(self):
        self.assertIn('handed [them] down', self.section)
        self.assertIn('Words in [brackets] are not in the Greek.', self.section)

    def test_no_dashes_and_balanced_markup(self):
        s = self.section
        self.assertNotIn('—', s)
        self.assertNotIn('–', s)
        for tag in ('div', 'p', 'ul', 'li', 'blockquote', 'span'):
            self.assertEqual(len(re.findall(r'<%s\b' % tag, s)), s.count('</%s>' % tag), tag)

    def test_insert_places_section_before_related_work(self):
        page = open(PAGE, encoding='utf-8').read()
        mts_preview.SHOW = True
        try:
            out = mts_preview.insert(page)
            with self.assertRaises(ValueError):
                mts_preview.insert('<div class="wrap"></div>')
        finally:
            mts_preview.SHOW = False
        anchor = '<h2>Related work</h2>' if '<h2>Related work</h2>' in page else '<h2>Who decides</h2>'
        self.assertLess(out.index('id="trial"'), out.index(anchor))
        self.assertEqual(out.count('id="trial"'), 1)


if __name__ == '__main__':
    unittest.main()
