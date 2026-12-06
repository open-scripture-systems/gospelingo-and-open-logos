"""The editor's answer shape: a fix that changes only the record of a verse (term_map, links, dialect_forms, notes, uncertain).

Two editors were refused on 2026-12-05 for the same cause. The script role finds things that live in the record of a verse, not in its
text (a Strong's number missing from term_map, a link described in words). Editor prompt version 1 said that every fix goes in "edits"
with before and after, and the check said that "edits" and "revised_verses" hold the same verses and that each "before" is in the
verse text. So a fix to the record only had no place:

- Mark 1:9-15, narrator in standard Japanese: the editor wrote the record fixes as "edits" in words ("term_map had no entry for ...").
- John 3:14-21, East Mikawa: the editor put the verses in "revised_verses" with their text unchanged and left "edits" empty.

Editor version 2 and the check now agree: a record-only fix is the verse in "revised_verses" with its text unchanged, and no edit.
These tests replay both refused answers, as they are stored in each run's refused/, against the run they were written for.
"""
import json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
sys.path.insert(0, MTS)
import pipeline as pl  # noqa: E402
import render  # noqa: E402

RUNS = os.path.join(MTS, 'pilot', 'runs')
BOOK = os.path.join(RUNS, 'Mrk.1.9-15.ja-nagoya-story-book')
EAST = os.path.join(RUNS, 'Jhn.3.14-21.ja-mikawa-east')


def refused(run):
    with open(os.path.join(run, 'refused', '09-editor-1.txt'), encoding='utf-8') as f:
        return render.parse_json_reply(f.read())


class RefusedEditors(unittest.TestCase):
    def test_east_mikawa_record_only_fixes_are_accepted_now(self):
        data = refused(EAST)
        self.assertEqual(data['edits'], [])
        drafted = {v['ref']: v['text'] for v in pl.output(EAST, 'drafter')['verses']}
        self.assertTrue(all(v['text'] == drafted[v['ref']] for v in data['revised_verses']))
        self.assertEqual(pl.answer_problems(EAST, 'editor', data), [])

    def test_mark_edits_in_words_are_refused_with_a_reason_that_says_what_to_do(self):
        data = refused(BOOK)
        problems = pl.answer_problems(BOOK, 'editor', data)
        self.assertEqual(len(problems), len(data['edits']))
        for p in problems:
            self.assertIn('not an edit', p)
            self.assertIn('"revised_verses" alone', p)
        # The same answer in the shape that version 2 asks for: the record fixes in revised_verses, no edits.
        self.assertEqual(pl.answer_problems(BOOK, 'editor', dict(data, edits=[])), [])

    def test_a_text_change_still_needs_an_edit(self):
        data = refused(EAST)
        v = dict(data['revised_verses'][0])
        v['text'] = v['text'].replace('。', '！', 1)
        problems = pl.answer_problems(EAST, 'editor', dict(data, revised_verses=[v] + data['revised_verses'][1:]))
        self.assertTrue(any('does not say how' in p for p in problems), problems)

    def test_an_edit_needs_its_verse_in_revised_verses(self):
        data = refused(EAST)
        ref = data['revised_verses'][0]['ref']
        before = pl.output(EAST, 'drafter')['verses'][0]['text'][:4]
        edit = {'ref': ref, 'before': before, 'after': before, 'because_of': [], 'rule': 'P2'}
        problems = pl.answer_problems(EAST, 'editor', dict(data, edits=[edit], revised_verses=data['revised_verses'][1:]))
        self.assertTrue(any('does not hold' in p for p in problems), problems)

    def test_the_prompt_says_where_a_record_only_fix_goes(self):
        r = pl.role('editor')
        self.assertGreaterEqual(r['version'], 2)
        with open(os.path.join(MTS, 'roles', 'editor_v%d.md' % r['version']), encoding='utf-8') as f:
            text = f.read().split('\n=== PROMPT ===\n', 1)[1]
        self.assertIn('If only the record of the verse changes', text)
        self.assertIn('do not list it in "edits"', text)


if __name__ == '__main__':
    unittest.main()
